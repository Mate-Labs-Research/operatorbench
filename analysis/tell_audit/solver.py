"""The tell solver: a face-value analyst that believes the records, with surface tells switched on or off.

Modes
- naive:     the face-value analyst. It follows every definition the question states with the obvious columns (the
             store's time zone, processed_at as the moment an order was placed, shipping after shipping discounts,
             a customer's history from the orders themselves, the stated 7-day approval rule, refund records), and it
             believes every record: a recorded payment is money, a refund record is money back, a fulfillment is a
             parcel taken (at its carrier scan, else when the label was made), every fulfilled line was sent, an order
             is cancelled or a test only if flagged, Paid means paid, a set's component lines are units.
- tells_v20: naive, plus the V2.0 literal tells (exact tags, app ids, note strings and gateway names).
- tells_gen: naive, plus generic keyword stems for the same tells and the V1 ones (test words, kept/cancel notes,
             exchange titles, label-never notes).
- scan_only: ablation; naive plus the one record rule both tell modes use (a label with no carrier scan is not
             taken unless an import tell excuses it), with no tells, to separate that rule from the words.
A tell overrides the belief for the instances it flags and nothing else. No mode reconciles amounts, matches
retries to failures or reads carrier timestamps against labels beyond the fallback above.
"""

from __future__ import annotations

import datetime as dt
import functools
import json
import math
import pathlib
import re
from dataclasses import dataclass, field
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

import rules as R
from common import ORDER_REF, bool_col, load_pack, text, utc

MODES = ("naive", "scan_only", "tells_v20", "tells_gen")
try:  # later builds also run the refit stems (rules.B2), read from that build's own surface.py
    from common import BUILD as _BUILD
    if _BUILD != "1":
        MODES = MODES + (f"tells_b{_BUILD}",)
except Exception:  # pragma: no cover
    pass
TZ = {"Eastern": "America/New_York", "Central": "America/Chicago", "Mountain": "America/Denver",
      "Arizona": "America/Phoenix", "Pacific": "America/Los_Angeles", "Atlantic": "America/Halifax"}
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                       "September", "October", "November", "December"], 1)}
MON3 = {m[:3].lower(): i for m, i in MONTHS.items()}
PAID = {"PAID", "PARTIALLY_REFUNDED", "REFUNDED", "PARTIALLY_PAID"}
CREDIT = {"shopify_store_credit", "gift_card"}
NOT_CARD = {"gift_card", "bogus", "shop_cash", "shopify_store_credit"}
NON_PRODUCT_TYPES = {"gift card", "insurance", "shipping protection", "package protection"}
SCANNED = {"IN_TRANSIT", "DELIVERED", "OUT_FOR_DELIVERY", "ATTEMPTED_DELIVERY", "READY_FOR_PICKUP", "PICKED_UP"}


def cents(x) -> float:
    return float(round(float(x) + 1e-9, 2))


# ---------------------------------------------------------------- question parsing


def tz_of(q: str) -> ZoneInfo:
    for name, zone in TZ.items():
        if re.search(rf"\b{name} time\b", q):
            return ZoneInfo(zone)
    return ZoneInfo("America/New_York")


def dates_in(q: str):
    out = []
    for m, d, y in re.findall(r"(January|February|March|April|May|June|July|August|September|October|November|December) "
                              r"(\d{1,2}), (\d{4})", q):
        out.append(dt.date(int(y), MONTHS[m], int(d)))
    return out


def month_in(q: str):
    m = re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) (\d{4})", q)
    y, mo = int(m.group(2)), MONTHS[m.group(1)]
    return dt.date(y, mo, 1), dt.date(y + (mo == 12), mo % 12 + 1, 1) - dt.timedelta(days=1)


def period_in(q: str):
    if "third quarter of 2026" in q:
        return dt.date(2026, 7, 1), dt.date(2026, 9, 30)
    d = dates_in(q)
    if len(d) >= 2 and ("through" in q or "between" in q):
        return d[0], d[1]
    return month_in(q)


def export_in(q: str, default=dt.datetime(2026, 12, 1, 12, 0, tzinfo=dt.timezone.utc)):
    m = re.search(r"exported at (\d{2}):(\d{2}) UTC on (\w+) (\d{1,2}), (\d{4})", q)
    if not m:
        return default
    hh, mm, mon, d, y = m.groups()
    return dt.datetime(int(y), MONTHS[mon], int(d), int(hh), int(mm), tzinfo=dt.timezone.utc)


# ---------------------------------------------------------------- a prepared pack


@dataclass
class Tells:
    free: set = field(default_factory=set)  # orders a tell says no customer paid for (free replacement, exchange, gift)
    test: set = field(default_factory=set)
    cancel: set = field(default_factory=set)
    exch_refunds: set = field(default_factory=set)
    kept_refunds: set = field(default_factory=set)
    label_never: set = field(default_factory=set)
    backorder: set = field(default_factory=set)
    pp_unpaid_lines: set = field(default_factory=set)
    pp_lines: set = field(default_factory=set)
    set_lines: set = field(default_factory=set)
    set_groups: dict = field(default_factory=dict)  # line -> (order, discount index): a set priced by one discount
    import_tagged: set = field(default_factory=set)
    noscan_rule: bool = False
    resent: dict = field(default_factory=dict)
    retried: dict = field(default_factory=dict)  # line refund -> date of the amount-only record a retry note marks
    shop_cash_is_payment: bool = False


class Pack:
    def __init__(self, pack_dir, zone: ZoneInfo):
        self.t = load_pack(str(pack_dir))
        self.zone = zone
        o = self.t["orders"].copy()
        o["oid"] = o["order_id"].astype(str)
        o["proc"] = utc(o["processed_at"])
        o["crt"] = utc(o["created_at"])
        o["day"] = o["proc"].dt.tz_convert(zone).dt.date
        o["num"] = o["name"].astype(str).str.replace(r"\D", "", regex=True)
        o["test_flag"] = bool_col(o["test"]) if "test" in o else False
        o["canc_flag"] = o["cancelled_at"].notna()
        o["fin"] = o["financial_status"].astype(str).str.upper()
        for c in ("total_price", "subtotal_price", "total_tax", "current_total_tax", "total_shipping_price",
                  "total_discounts", "current_subtotal_price"):
            if c in o:
                o[c] = pd.to_numeric(o[c], errors="coerce").fillna(0.0)
        self.o = o.set_index("oid", drop=False)
        li = self.t.get("line_items")
        if li is not None:
            li = li.copy()
            li["lid"] = li["line_id"].astype(str)
            li["oid"] = li["order_id"].astype(str)
            for c in ("original_total", "discounted_total", "quantity"):
                li[c] = pd.to_numeric(li[c], errors="coerce").fillna(0.0)
            al = self.t.get("line_discount_allocations")
            alloc = (al.assign(a=pd.to_numeric(al["amount"], errors="coerce")).groupby(al["line_id"].astype(str))["a"].sum()
                     if al is not None else pd.Series(dtype=float))
            li["disc"] = li["lid"].map(alloc).fillna(0.0)
            li["net"] = li["original_total"] - li["disc"]
            ptype = text(li["product_type"]).str.lower()
            title = text(li["title"]).str.lower()
            li["product"] = ~ptype.isin(NON_PRODUCT_TYPES) & ~title.str.contains("gift card|package protection|shipping protection|route protection|tip")
            li["giftcard"] = ptype.eq("gift card") | title.str.contains("gift card")
            ltl = self.t.get("line_tax_lines")
            tax = (ltl.assign(a=pd.to_numeric(ltl["amount"], errors="coerce")).groupby(ltl["line_id"].astype(str))["a"].sum()
                   if ltl is not None else pd.Series(dtype=float))
            li["tax"] = li["lid"].map(tax).fillna(0.0)
            self.li = li.set_index("lid", drop=False)
        else:
            self.li = None
        tx = self.t.get("transactions")
        if tx is not None:
            tx = tx.copy()
            tx["oid"] = tx["order_id"].astype(str)
            tx["amount"] = pd.to_numeric(tx["amount"], errors="coerce").fillna(0.0)
            tx["at"] = utc(tx["created_at"])
            tx["gw"] = text(tx["gateway"])
        self.tx = tx
        rf = self.t.get("refunds")
        if rf is not None:
            rf = rf.copy()
            rf["rid"] = rf["refund_id"].astype(str)
            rf["oid"] = rf["order_id"].astype(str)
            rf["at"] = utc(rf["created_at"])
            rf["amount"] = pd.to_numeric(rf["amount"], errors="coerce").fillna(0.0)
        self.rf = rf
        rli = self.t.get("refund_line_items")
        if rli is not None:
            rli = rli.copy()
            rli["rid"] = rli["refund_id"].astype(str)
            rli["lid"] = rli["line_id"].astype(str)
            rli["oid"] = rli["order_id"].astype(str)
            for c in ("subtotal", "total_tax", "quantity"):
                rli[c] = pd.to_numeric(rli[c], errors="coerce").fillna(0.0)
        self.rli = rli
        self.rli_synthetic = False
        if rli is None and rf is not None and "current_subtotal_price" in o.columns and "bank_v1_synth" in str(pack_dir):
            # A pack with the real routine packs' tables (build 2): no refund line table. As real_solver.py does, the
            # product value and tax on an order's refund records are its subtotal and tax less the current ones,
            # shared across its records by amount, under one stand-in line per order.
            oo = self.o
            gone = (oo["subtotal_price"] - oo["current_subtotal_price"]).clip(lower=0)
            gone_tax = (oo["total_tax"] - pd.to_numeric(oo.get("current_total_tax", oo["total_tax"]), errors="coerce").fillna(0)).clip(lower=0)
            tot = rf.groupby("oid")["amount"].sum()
            cnt = rf.groupby("oid").size()
            rows = []
            for rid, oid, amt in zip(rf["rid"], rf["oid"], rf["amount"]):
                base = tot.get(oid, 0.0)
                share = (amt / base) if base > 0 else 1.0 / cnt.get(oid, 1)
                rows.append({"rid": rid, "lid": f"__order__{oid}", "oid": oid, "subtotal": gone.get(oid, 0.0) * share,
                             "total_tax": gone_tax.get(oid, 0.0) * share, "quantity": 0.0})
            self.rli = pd.DataFrame(rows, columns=["rid", "lid", "oid", "subtotal", "total_tax", "quantity"])
            self.rli_synthetic = True
        f = self.t.get("fulfillments")
        if f is not None:
            f = f.copy()
            f["fid"] = f["fulfillment_id"].astype(str)
            f["oid"] = f["order_id"].astype(str)
            f["crt"] = utc(f["created_at"])
            f["it"] = utc(f["in_transit_at"])
            f["dl"] = utc(f["delivered_at"])
            f["ok"] = f["status"].astype(str).eq("SUCCESS") if "status" in f else True
            f["noscan"] = f["it"].isna() & f["dl"].isna()
        self.f = f
        fli = self.t.get("fulfillment_line_items")
        if fli is not None:
            fli = fli.copy()
            fli["fid"] = fli["fulfillment_id"].astype(str)
            fli["lid"] = fli["line_id"].astype(str)
            fli["quantity"] = pd.to_numeric(fli["quantity"], errors="coerce").fillna(0.0)
        self.fli = fli
        sl = self.t.get("shipping_lines")
        self.ship_net = (sl.assign(v=pd.to_numeric(sl["discounted_price"], errors="coerce")).groupby(sl["order_id"].astype(str))["v"].sum()
                         if sl is not None else None)
        self._tells = {}

    # ---- helpers
    def local(self, ts: pd.Series) -> pd.Series:
        return ts.dt.tz_convert(self.zone).dt.date

    @functools.cached_property
    def money_in(self) -> pd.Series:
        if self.tx is None:
            return pd.Series(dtype=float)
        ok = self.tx[(self.tx["status"] == "SUCCESS") & self.tx["kind"].isin(["SALE", "CAPTURE"]) & (self.tx["gw"] != "bogus")]
        return ok.groupby("oid")["amount"].sum()

    def tells(self, mode: str) -> Tells:
        if mode not in self._tells:
            self._tells[mode] = make_tells(self, mode)
        return self._tells[mode]


FREE_TITLE = re.compile(r"free (?:sample|gift)|\bgifted\b|exchange credit|replacement|no.?charge|\bseeding\b|influencer|"
                        r"\bcomp(?:ed|'d)?\b|warranty|creator", re.I)
RETURN_NOTE = re.compile(r"\breturn|sent back|came back|received back|\bRMA\b", re.I)
RESEND_WORDS = re.compile(R.GEN["replacement_note"].pattern + "|" + R.GEN["label_never"].pattern, re.I)


GROUPS = {"free": ["free"], "test": ["test"], "cancel": ["cancel"], "refund_notes": ["exch_refunds", "kept_refunds", "retried"],
          "scan": ["noscan_rule", "import_tagged", "label_never", "backorder"], "post_purchase": ["pp_unpaid_lines", "pp_lines"],
          "set": ["set_lines", "set_groups"], "resent": ["resent"], "shop_cash": ["shop_cash_is_payment"]}


def make_tells(p: Pack, mode: str) -> Tells:
    T = Tells()
    if mode == "naive":
        return T
    if "-" in mode:  # every tell but one group, e.g. "tells_gen-set" (the ablation in part2_ablation.py)
        base, group = mode.split("-", 1)
        full = p.tells(base)
        blank = Tells()
        for attr in Tells.__dataclass_fields__:
            setattr(T, attr, getattr(blank, attr) if attr in GROUPS[group] else getattr(full, attr))
        return T
    if ":" in mode:  # one tell group alone, e.g. "tells_gen:set" (the ablation in part2_ablation.py)
        base, group = mode.split(":", 1)
        full = p.tells(base)
        for attr in GROUPS[group]:
            setattr(T, attr, getattr(full, attr))
        return T
    if mode == "scan_only":  # ablation: the no-scan rule alone, with no tag to excuse imported labels
        T.noscan_rule = True
        return T
    t = p.t
    b2 = mode in ("tells_b2", "tells_b3") and bool(R.B2)
    gen = mode in ("tells_gen", "tells_b2", "tells_b3")
    if gen:
        T.free = R.free_replacement_gen(t) | R.exchange_order_gen(t)
        da = t.get("discount_applications")
        if da is not None and "title" in da:
            hit = text(da["title"]).map(lambda s: bool(FREE_TITLE.search(s))) | text(da.get("code", pd.Series("", index=da.index))).map(lambda s: bool(FREE_TITLE.search(s)))
            T.free |= set(da.loc[hit, "order_id"].astype(str))
        T.test = R.test_words_gen(t)
        T.cancel = R.cancel_note_gen(t) or set()
        T.exch_refunds = R.exchange_note_gen(t) or set()
        T.kept_refunds = R.kept_note_gen(t) or set()
        T.label_never = R.label_never_gen(t) or set()
        T.backorder = R.backorder_gen(t)
        pp_orders = R.pp_declined_gen(t) or set()
        pp_title = R.GEN["post_purchase_title"]
        T.import_tagged = R.import_tag_gen(t)
        T.shop_cash_is_payment = True
        if b2:
            T.free |= R.free_order_b2(t)
            T.test |= R.test_words_b2(t)
            pp_title = re.compile(R.GEN["post_purchase_title"].pattern + "|" + R.B2["post_purchase_title"].pattern, re.I)
            d_ = t.get("discount_applications")
            if d_ is not None and "title" in d_:
                pp_b2 = set(d_.loc[text(d_["title"]).map(lambda s_: bool(pp_title.search(s_.strip()))), "order_id"].astype(str))
                pp_orders = (pp_orders or set()) | (pp_b2 & R._declined_sale_orders(t))
    else:
        T.free = (R.free_replacement_v20(t) | R.exchange_source_v20(t) | R.exchange_tag_v20(t) | R.exchange_code_v20(t))
        T.exch_refunds = R.exchange_note_v20(t) or set()
        T.label_never = R.label_never_v20(t) or set()
        T.backorder = R.backorder_v20(t)
        pp_orders = R.pp_declined_v20(t) or set()
        pp_title = re.compile(re.escape(R.V20["post_purchase_title"]))
        T.import_tagged = R.import_tag_v20(t) | R.import_source_v20(t)
    T.noscan_rule = True
    # a retry note: the latest line refund on the order before the retry record is the one that failed and was
    # paid on the retry's date
    rf = p.rf
    if rf is not None and "note" in rf:
        notes = text(rf["note"])
        hit = (notes == R.V20["retry_note"]) if not gen else notes.map(lambda s_: bool(R.GEN["retry_note"].search(s_)))
        with_lines = set(p.rli["rid"]) if p.rli is not None else set()
        for oid, at in zip(rf.loc[hit, "oid"], rf.loc[hit, "at"]):
            cand = rf[(rf["oid"] == oid) & rf["rid"].isin(with_lines) & (rf["at"] < at)].sort_values("at")
            if len(cand):
                T.retried[cand["rid"].iloc[-1]] = at
    # post-purchase lines: lines carrying a discount whose title names the post-purchase offer
    da, al = t.get("discount_applications"), t.get("line_discount_allocations")
    if da is not None and al is not None and "title" in da:
        idx = da.loc[text(da["title"]).map(lambda s: bool(pp_title.search(s))), ["order_id", "index"]].astype(str)
        keys = set(zip(idx["order_id"], idx["index"]))
        hit = [(str(a), str(b)) in keys for a, b in zip(al["order_id"], al["discount_application_index"])]
        lines = al.loc[hit]
        T.pp_lines = set(lines["line_id"].astype(str))
        T.pp_unpaid_lines = set(lines.loc[lines["order_id"].astype(str).isin(pp_orders), "line_id"].astype(str))
    if p.li is not None:
        li = p.li
        hit = text(li["variant_title"]).str.contains("Set piece", case=False) | text(li.get("sku", pd.Series("", index=li.index))).str.startswith("SETPC-")
        T.set_lines = set(li.loc[hit, "lid"])
    if b2 and da is not None and al is not None and "title" in da:
        # a set priced by one automatic discount whose title is a set-discount pool string: its pieces are one unit
        idx = da.loc[text(da["title"]).map(lambda s_: bool(R.B2["bundle_title"].match(s_.strip()))), ["order_id", "index"]].astype(str)
        keys = set(zip(idx["order_id"], idx["index"]))
        for a_, b_, lid in zip(al["order_id"].astype(str), al["discount_application_index"].astype(str), al["line_id"].astype(str)):
            if (a_, b_) in keys:
                T.set_groups[lid] = (a_, b_)
    # resend links: a note with resend words naming a later order
    o = p.o
    if "note" in o:
        num_of = dict(zip(o["oid"], pd.to_numeric(o["num"], errors="coerce")))
        by_num = dict(zip(o["num"], o["oid"]))
        pat = R.GEN["replacement_note"] if gen else re.compile(R.V20["replacement_note"])
        for oid, note in zip(o["oid"], text(o["note"])):
            if not note or not (pat.search(note) or (gen and RESEND_WORDS.search(note))):
                continue
            for n in ORDER_REF.findall(note):
                other = by_num.get(n)
                if other and other != oid and (num_of.get(other) or 0) > (num_of.get(oid) or 0):
                    T.resent[oid] = o.at[other, "name"]
                    break
    return T


# ---------------------------------------------------------------- shared order sets


def placed_in(p: Pack, start: dt.date, end: dt.date) -> pd.Series:
    return (p.o["day"] >= start) & (p.o["day"] <= end)


def is_test(p: Pack, T: Tells) -> pd.Series:
    return p.o["test_flag"] | p.o["oid"].isin(T.test)


def is_cancelled(p: Pack, T: Tells) -> pd.Series:
    return p.o["canc_flag"] | p.o["oid"].isin(T.cancel)


def is_paid(p: Pack, T: Tells) -> pd.Series:
    return p.o["fin"].isin(PAID) & ~p.o["oid"].isin(T.free)


def product_lines(p: Pack, oids, T: Tells, drop_unpaid=True) -> pd.DataFrame:
    li = p.li[p.li["oid"].isin(set(oids)) & p.li["product"]]
    if drop_unpaid:
        li = li[~li["lid"].isin(T.pp_unpaid_lines)]
    return li


def refund_lines_in(p: Pack, T: Tells, start=None, end=None) -> pd.DataFrame:
    """Product lines on refund records (believed as money back), optionally by the refund's local day."""
    if p.rli is None:
        return pd.DataFrame(columns=["oid", "lid", "subtotal", "rid", "total_tax", "quantity"])
    rl = p.rli.merge(p.rf[["rid", "at"]], on="rid", how="left")
    rl = rl[~rl["rid"].isin(T.exch_refunds | T.kept_refunds)]
    if T.retried:
        rl["at"] = [T.retried.get(r, a) for r, a in zip(rl["rid"], rl["at"])]
    if start is not None:
        d = rl["at"].dt.tz_convert(p.zone).dt.date
        rl = rl[(d >= start) & (d <= end)]
    if p.rli_synthetic:  # order-level stand-ins (no refund line table): taken as product value
        return rl
    prod = set(p.li.loc[p.li["product"], "lid"])
    return rl[rl["lid"].isin(prod)]


def fulfillment_times(p: Pack, T: Tells) -> pd.DataFrame:
    """Fulfillments believed taken, with the time: the carrier scan, else when the label was made. With tells, a label
    with no scan on an order not tagged as imported is not taken, nor is any label on an order whose note says the
    label was never picked up, nor a later fulfillment re-using an earlier label on an order a backorder tell flags."""
    f = p.f[p.f["ok"]].copy()
    f["when"] = f["it"].fillna(f["dl"]).fillna(f["crt"])
    if T.noscan_rule:
        f.loc[f["noscan"] & ~f["oid"].isin(T.import_tagged), "when"] = pd.NaT
    if T.label_never:
        f.loc[f["oid"].isin(T.label_never), "when"] = pd.NaT
    if T.backorder:
        bo = f[f["oid"].isin(T.backorder)].sort_values("crt")
        fake = []
        for oid, g in bo.groupby("oid"):
            if "tracking_ids" in g:
                seen = {}
                for fid, trk, crt in zip(g["fid"], text(g["tracking_ids"]), g["crt"]):
                    if trk and trk in seen and crt - seen[trk] > pd.Timedelta(hours=12):
                        fake.append(fid)
                    seen.setdefault(trk, crt)
            elif len(g) > 1:
                fake += list(g["fid"].iloc[1:])
        f.loc[f["fid"].isin(fake), "when"] = pd.NaT
    return f


def business_deadline(day: dt.date, days: int, zone) -> pd.Timestamp:
    d = day
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    added = 0
    while added < days:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return pd.Timestamp(dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=zone)).tz_convert("UTC")


# ---------------------------------------------------------------- synthetic families


def f_sales_tax(p: Pack, q: str, fields, T: Tells):
    s, e = period_in(q)
    o = p.o
    home = "CA" if "Canada" in q or "province" in q else "US"
    sel = o[placed_in(p, s, e) & ~is_test(p, T) & is_paid(p, T) & o["shipping_province_code"].notna()]
    if "shipping_country_code" in sel:
        sel = sel[sel["shipping_country_code"].fillna(home).astype(str) == home]
    tax = sel.set_index("oid")["total_tax"].copy()
    if p.rf is not None and "shipping_tax" in p.rf and p.rli is not None:
        # tax given back on refund records (believed), less the refunds a tell says moved no money
        rf = p.rf[p.rf["oid"].isin(set(tax.index)) & ~p.rf["rid"].isin(T.exch_refunds)]
        back = p.rli[p.rli["rid"].isin(set(rf["rid"]))].groupby("oid")["total_tax"].sum()
        back = back.add(pd.to_numeric(rf["shipping_tax"], errors="coerce").groupby(rf["oid"]).sum(), fill_value=0.0)
        tax = tax.sub(back, fill_value=0.0)
        unpaid = p.li[p.li["lid"].isin(T.pp_unpaid_lines)]
        tax = tax.sub(unpaid.groupby("oid")["tax"].sum(), fill_value=0.0)
    else:
        tax = sel.set_index("oid")["current_total_tax"]
    by = tax.groupby(sel.set_index("oid")["shipping_province_code"].astype(str).reindex(tax.index)).sum()
    named = [f for f in fields if re.fullmatch(r"sales_tax_[a-z]{2}", f)]
    ans = {f: cents(by.get(f[-2:].upper(), 0.0)) for f in named}
    other = [f for f in fields if f.startswith("sales_tax_other")]
    if other:
        ans[other[0]] = cents(by[[s_ for s_ in by.index if f"sales_tax_{s_.lower()}" not in named]].sum())
    ans["sales_tax_total"] = cents(by.sum())
    return ans


def f_monthly_close(p: Pack, q: str, fields, T: Tells):
    s, e = month_in(q)
    o = p.o
    keep = ~is_test(p, T) & ~is_cancelled(p, T)
    sel = o[placed_in(p, s, e) & keep & is_paid(p, T)]
    ids = set(sel["oid"])
    prod = product_lines(p, ids, T)
    li = p.li[p.li["oid"].isin(ids)]
    gc = li[li["giftcard"] & ~li["lid"].isin(T.pp_unpaid_lines)]
    ok_orders = set(o.loc[keep & is_paid(p, T), "oid"])
    rl = refund_lines_in(p, T, s, e)
    rl = rl[rl["oid"].isin(ok_orders)]
    ship = p.ship_net.reindex(list(ids)).fillna(0.0).sum() if p.ship_net is not None else sel["total_shipping_price"].sum()
    ans = {"orders": len(sel), "gross_sales": cents(prod["original_total"].sum()), "discounts": cents(prod["disc"].sum()),
           "returns": cents(rl["subtotal"].sum()), "shipping": cents(ship), "gift_card_sales": cents(gc["net"].sum())}
    ans["net_sales"] = cents(ans["gross_sales"] - ans["discounts"] - ans["returns"])
    return ans


def needs_to_ship(p: Pack, ids) -> dict:
    """order -> {line: units still on it}: lines that need shipping, less units refunded or removed."""
    li = p.li[p.li["oid"].isin(set(ids))]
    li = li[bool_col(li["requires_shipping"])] if "requires_shipping" in li else li
    refunded = p.rli.groupby("lid")["quantity"].sum() if p.rli is not None else pd.Series(dtype=float)
    out = {}
    for oid, lid, qty in zip(li["oid"], li["lid"], li["quantity"]):
        left = qty - refunded.get(lid, 0.0)
        if left > 0:
            out.setdefault(oid, {})[lid] = left
    return out


def f_ship_speed(p: Pack, q: str, fields, T: Tells):
    s, e = month_in(q)
    days = int(re.search(r"within (\d) business days", q).group(1))
    cutoff_day = dates_in(q.split("not been sent by the end of", 1)[-1])[0]
    cutoff = pd.Timestamp(dt.datetime(cutoff_day.year, cutoff_day.month, cutoff_day.day, 23, 59, 59, tzinfo=p.zone)).tz_convert("UTC")
    o = p.o
    sel = o[placed_in(p, s, e) & ~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T) & (o["source_name"].astype(str) != "pos")]
    needs = needs_to_ship(p, sel["oid"])
    f = fulfillment_times(p, T)
    f = f[f["oid"].isin(set(needs))]
    pct = [f_ for f_ in fields if f_.startswith("first_parcel_within")]
    if p.fli is None:
        # no fulfillment line table (build 2, as real packs): an order is fully sent when its status is Fulfilled and
        # every fulfillment on it is believed taken by the cutoff (real_solver.py's reading)
        by = dict(tuple(f.groupby("oid")))
        fstat = o["fulfillment_status"].astype(str).str.upper()
        n = quick = late = 0
        for oid in needs:
            n += 1
            g = by.get(oid)
            whens = g["when"] if g is not None else pd.Series(dtype="datetime64[ns, UTC]")
            first = whens.min()
            if pd.notna(first) and first <= business_deadline(o.at[oid, "day"], days, p.zone):
                quick += 1
            if not (fstat.get(oid) == "FULFILLED" and len(whens) and whens.notna().all() and whens.max() <= cutoff):
                late += 1
        return {"orders": n, pct[0]: round(100.0 * quick / n, 2) if n else 0.0, "not_fully_sent_by_cutoff": late}
    fl = p.fli.merge(f[["fid", "oid", "when"]], on="fid")
    shippable = set(p.li.loc[bool_col(p.li["requires_shipping"]), "lid"]) if "requires_shipping" in p.li else set(p.li["lid"])
    fl = fl[fl["lid"].isin(shippable)]
    by_order = dict(tuple(fl.groupby("oid")))
    empty = fl.iloc[0:0]
    n = quick = late = 0
    for oid, need in needs.items():
        n += 1
        mine = by_order.get(oid, empty)
        first = mine["when"].min()  # the first parcel counts whatever later happened to the items in it
        if pd.notna(first) and first <= business_deadline(o.at[oid, "day"], days, p.zone):
            quick += 1
        mine = mine[mine["lid"].isin(need)]
        sent = mine[mine["when"].notna() & (mine["when"] <= cutoff)].groupby("lid")["quantity"].sum()
        if any(sent.get(l, 0.0) < q_ for l, q_ in need.items()):
            late += 1
    pct = [f_ for f_ in fields if f_.startswith("first_parcel_within")]
    return {"orders": n, pct[0]: round(100.0 * quick / n, 2) if n else 0.0, "not_fully_sent_by_cutoff": late}


def first_paid_orders(p: Pack, T: Tells) -> pd.DataFrame:
    o = p.o
    base = o[~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T) & o["customer_id"].notna()].sort_values("proc")
    return base


def product_value(p: Pack, ids, T: Tells) -> pd.Series:
    """order -> products net of discounts, less products refunded (believed as returns unless a tell says no)."""
    prod = product_lines(p, ids, T)
    val = prod.groupby("oid")["net"].sum()
    rl = refund_lines_in(p, T)
    back = rl[rl["oid"].isin(set(ids))].groupby("oid")["subtotal"].sum()
    return val.sub(back, fill_value=0.0)


def f_new_vs_returning(p: Pack, q: str, fields, T: Tells):
    s, e = month_in(q)
    base = first_paid_orders(p, T)
    first_day = base.groupby("customer_id")["day"].min()
    sel = base[(base["day"] >= s) & (base["day"] <= e)]
    is_new = sel["customer_id"].map(first_day).between(s, e)
    val = product_value(p, sel["oid"], T)
    v = sel["oid"].map(val).fillna(0.0)
    return {"new_customers": int(sel.loc[is_new, "customer_id"].nunique()),
            "returning_customers": int(sel.loc[~is_new, "customer_id"].nunique()),
            "new_customer_orders": int(is_new.sum()),
            "new_customer_product_sales": cents(v[is_new].sum()),
            "returning_customer_product_sales": cents(v[~is_new].sum())}


def f_welcome_codes(p: Pack, q: str, fields, T: Tells):
    s, e = dates_in(q)[0], dates_in(q)[1]
    codes = [f[: -len("_new_customers")] for f in fields if f.endswith("_new_customers")]
    base = first_paid_orders(p, T)
    firsts = base.groupby("customer_id").head(1)
    firsts = firsts[(firsts["day"] >= s) & (firsts["day"] <= e)]
    dc = text(firsts["discount_codes"]) if "discount_codes" in firsts else text(firsts["discount_code"])
    li = product_lines(p, firsts["oid"], T, drop_unpaid=False)
    li = li[~li["lid"].isin(T.pp_lines)]  # the basket chosen at checkout: a post-purchase line is not in it
    basket = li.groupby("oid")["net"].sum()
    disc = li.groupby("oid")["disc"].sum()
    times = base.groupby("customer_id")["proc"].apply(list)
    ans = {}
    for c in codes:
        hit = firsts[dc.map(lambda s_: c in [x.strip().lower() for x in s_.split("|")])]
        n = len(hit)
        rep = 0
        for cid, t0 in zip(hit["customer_id"], hit["proc"]):
            rep += any(t0 < t <= t0 + pd.Timedelta(days=60) for t in times.get(cid, []))
        ans[f"{c}_new_customers"] = n
        ans[f"{c}_avg_basket"] = cents(hit["oid"].map(basket).fillna(0).mean()) if n else 0.0
        ans[f"{c}_discount_total"] = cents(hit["oid"].map(disc).fillna(0).sum())
        ans[f"{c}_repeat_60d_pct"] = round(100.0 * rep / n, 2) if n else 0.0
    return ans


def f_refunds_scorecard(p: Pack, q: str, fields, T: Tells):
    s, e = period_in(q)
    o = p.o
    sel = o[placed_in(p, s, e) & ~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T)]
    ids = set(sel["oid"])
    collected = p.money_in.reindex(list(ids)).fillna(0.0).sum()
    tx = p.tx[p.tx["oid"].isin(ids) & (p.tx["kind"] == "REFUND") & (p.tx["status"] == "SUCCESS")]
    cash_rule = T.shop_cash_is_payment or "Shop Cash put back on a refund as money paid back" in q
    credit_gw = CREDIT if cash_rule else CREDIT | {"shop_cash"}
    credit = tx.loc[tx["gw"].isin(credit_gw), "amount"].sum()
    back = tx.loc[~tx["gw"].isin(credit_gw), "amount"].sum()
    tot = back + credit
    return {"paid_orders": len(sel), "collected": cents(collected), "refunded_to_payment": cents(back),
            "store_credit_issued": cents(credit), "refund_rate_pct": round(100.0 * tot / collected, 2) if collected else 0.0,
            "store_credit_share_pct": round(100.0 * credit / tot, 2) if tot else 0.0}


def f_card_approvals(p: Pack, q: str, fields, T: Tells):
    now = pd.Timestamp(export_in(q))
    since = dates_in(q.split("since", 1)[-1])[0]
    o = p.o
    keep = o[~is_test(p, T) & ~is_cancelled(p, T)]
    tx = p.tx[p.tx["oid"].isin(set(keep["oid"]))]
    auths = tx[(tx["kind"] == "AUTHORIZATION") & (tx["status"] == "SUCCESS") & (tx["gw"] != "shop_cash")]
    closed = set(tx.loc[tx["kind"].isin(["CAPTURE", "VOID"]) & (tx["status"] == "SUCCESS"), "parent_transaction_id"].dropna().astype(str))
    failed_cap = set(tx.loc[(tx["kind"] == "CAPTURE") & (tx["status"] == "FAILURE"), "oid"])
    auths = auths.assign(is_open=~auths["transaction_id"].astype(str).isin(closed))  # once, not per order
    awaiting = amount = lost_n = 0
    lost_amt = 0.0
    for oid, g in auths.groupby("oid"):
        open_ = g[g["is_open"]]
        fresh = open_[now - open_["at"] < pd.Timedelta(days=7)]
        if len(fresh):
            awaiting += 1
            amount += fresh["amount"].sum()
        if o.at[oid, "day"] >= since:
            lapsed = oid in failed_cap or (len(open_) and (now - open_["at"] >= pd.Timedelta(days=7)).any())
            if lapsed and p.money_in.get(oid, 0.0) <= 0:
                lost_n += 1
                lost_amt += o.at[oid, "total_price"]
    return {"orders_awaiting_capture": awaiting, "amount_capturable": cents(amount), "orders_lost": lost_n,
            "amount_lost": cents(lost_amt)}


def slug(t: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in str(t).lower()).strip("_")


def f_sale_review(p: Pack, q: str, fields, T: Tells):
    s, e = dates_in(q)[0], dates_in(q)[1]
    o = p.o
    sel = o[placed_in(p, s, e) & ~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T)]
    li = product_lines(p, sel["oid"], T)
    units, sales = {}, {}
    seen = set()
    for _, l in li.iterrows():
        k = slug(l["product_type"])
        if l["lid"] in T.set_lines and pd.notna(l.get("line_item_group_id")):
            g = (l["oid"], l["line_item_group_id"])
            if g not in seen:
                seen.add(g)
                units[k] = units.get(k, 0) + float(pd.to_numeric(l.get("line_item_group_quantity"), errors="coerce") or 1)
        elif l["lid"] in T.set_groups:
            g = T.set_groups[l["lid"]]
            if g not in seen:
                seen.add(g)
                units[k] = units.get(k, 0) + l["quantity"]
        else:
            units[k] = units.get(k, 0) + l["quantity"]
        sales[k] = sales.get(k, 0.0) + l["net"]
    ans = {}
    for f in fields:
        kind, _, k = f.partition("_")
        ans[f] = int(units.get(k, 0)) if kind == "units" else cents(sales.get(k, 0.0))
    return ans


# ---------------------------------------------------------------- support


DATE_RE = [
    (re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})(?:st|nd|rd|th)?\b", re.I), "md"),
    (re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)? (?:of )?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b", re.I), "dm"),
    (re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?\b"), "num"),
]
AMOUNT_RE = re.compile(r"(?:CA\$|\$|USD ?)\s?([\d,]+\.\d{2})|([\d,]+\.\d{2}) ?(?:USD|CAD|dollars)")


def ticket_date(msg: str):
    for pat, kind in DATE_RE:
        m = pat.search(msg)
        if not m:
            continue
        try:
            if kind == "md":
                return dt.date(2026, MON3[m.group(1)[:3].lower()], int(m.group(2)))
            if kind == "dm":
                return dt.date(2026, MON3[m.group(2)[:3].lower()], int(m.group(1)))
            return dt.date(2026, int(m.group(1)), int(m.group(2)))
        except ValueError:
            continue
    return None


def find_title(p: Pack, msg: str, oid=None):
    li = p.li if oid is None else p.li[p.li["oid"] == oid]
    low = msg.lower()
    best = None
    for title in sorted(set(text(li["title"])), key=len, reverse=True):
        if title and title.lower() in low:
            best = title
            break
    return best


def resolve_order(p: Pack, msg: str):
    o = p.o
    nums = set(re.findall(r"\d{3,}", msg.replace(",", "")))
    hit = o[o["num"].isin(nums)]
    if len(hit):
        return hit["oid"].iloc[0]
    day = ticket_date(msg)
    title = find_title(p, msg)
    cand = o[o["day"] == day] if day else o.iloc[0:0]
    m = AMOUNT_RE.search(msg)
    if m and len(cand):
        amt = float((m.group(1) or m.group(2)).replace(",", ""))
        c2 = cand[(cand["total_price"] - amt).abs() < 0.005]
        if len(c2):
            return c2["oid"].iloc[0]
    if title is not None:
        with_item = set(p.li.loc[text(p.li["title"]) == title, "oid"])
        c2 = cand[cand["oid"].isin(with_item)] if len(cand) else o[o["oid"].isin(with_item)].sort_values("proc").tail(1)
        if len(c2):
            return c2["oid"].iloc[0]
    return cand["oid"].iloc[0] if len(cand) else None


def f_support(p: Pack, q: str, fields, T: Tells):
    now = pd.Timestamp(export_in(q))
    fee_m = re.search(r"less a \$?([\d.]+) return fee", q)
    fee = float(fee_m.group(1)) if fee_m else 0.0
    cash_rule = T.shop_cash_is_payment or "Shop Cash put back on a refund counts as money paid back" in q
    credit_gw = CREDIT if cash_rule else CREDIT | {"shop_cash"}
    tickets = dict(re.findall(r'Ticket (\d+): (.*)', q))
    ans = {}
    f_taken = fulfillment_times(p, T) if p.f is not None else None
    for f in fields:
        m = re.match(r"t(\d+)_(.*)", f)
        k, what = m.group(1), m.group(2)
        msg = tickets.get(k, "")
        if what in ("paid_back_last_60_days", "store_credit_last_60_days") or (what == "still_owed" and "Customer C" in msg):
            cid = re.search(r"Customer (C\d+)", msg)
            oids = set(p.o.loc[p.o["customer_id"].astype(str) == (cid.group(1) if cid else ""), "oid"])
            tx = p.tx[p.tx["oid"].isin(oids) & (p.tx["kind"] == "REFUND") & (p.tx["status"] == "SUCCESS") & (p.tx["at"] >= now - pd.Timedelta(days=60))]
            ans[f] = cents(tx.loc[~tx["gw"].isin(credit_gw), "amount"].sum()) if what.startswith("paid") else (
                cents(tx.loc[tx["gw"].isin(credit_gw), "amount"].sum()) if what.startswith("store") else 0.0)
            continue
        oid = resolve_order(p, msg)
        if oid is None:
            ans[f] = None
            continue
        tx = p.tx[p.tx["oid"] == oid]
        if what in ("successful_charges", "total_charged"):
            ok = tx[tx["kind"].isin(["SALE", "CAPTURE"]) & (tx["status"] == "SUCCESS") & ~tx["gw"].isin(NOT_CARD)]
            ans[f] = len(ok) if what == "successful_charges" else cents(ok["amount"].sum())
        elif what in ("second_charge_paid_for", "other_charge_was_for"):
            pp = p.li[(p.li["oid"] == oid) & p.li["lid"].isin(T.pp_lines - T.pp_unpaid_lines)]
            ans[f] = pp["title"].iloc[0] if len(pp) else "none"
        elif what in ("paid_back_to_payment", "store_credit_issued", "still_owed"):
            ok = tx[(tx["kind"] == "REFUND") & (tx["status"] == "SUCCESS")]
            ans[f] = (cents(ok.loc[~ok["gw"].isin(credit_gw), "amount"].sum()) if what == "paid_back_to_payment" else
                      cents(ok.loc[ok["gw"].isin(credit_gw), "amount"].sum()) if what == "store_credit_issued" else 0.0)
        elif what in ("carrier_took_parcel",):
            mine = f_taken[f_taken["oid"] == oid]
            ans[f] = "yes" if (mine["when"].notna() & (mine["when"] <= now)).any() else "no"
        elif what in ("resent_on", "already_sent_again"):
            ans[f] = T.resent.get(oid, "none")
        elif what in ("item_left_warehouse", "already_refunded", "refund_due_now"):
            title = find_title(p, msg, oid)
            lines = p.li[(p.li["oid"] == oid) & (text(p.li["title"]) == (title or ""))]
            lid = lines["lid"].iloc[0] if len(lines) else None
            mine = f_taken[f_taken["oid"] == oid]
            if p.fli is None:  # no line table: the item left if every fulfillment on the order is believed taken
                left = lid is not None and len(mine) > 0 and mine["when"].notna().all()
            else:
                fl = p.fli[p.fli["fid"].isin(set(mine.loc[mine["when"].notna(), "fid"]))]
                left = lid is not None and lid in set(fl["lid"])
            already = 0.0
            if lid is not None and p.rli is not None and not p.rli_synthetic:
                r = p.rli[p.rli["lid"] == lid]
                already = cents((r["subtotal"] + r["total_tax"]).sum())
            due = 0.0 if left or already or lid is None else cents(lines["net"].iloc[0] + lines["tax"].iloc[0])
            ans[f] = "yes" if left and what == "item_left_warehouse" else ("no" if what == "item_left_warehouse" else
                                                                           already if what == "already_refunded" else due)
        elif what in ("can_return", "refund_to_payment", "store_credit_option"):
            title = find_title(p, msg, oid)
            lines = p.li[(p.li["oid"] == oid) & (text(p.li["title"]) == (title or ""))]
            if not len(lines):
                ans[f] = "no" if what == "can_return" else 0.0
                continue
            l = lines.iloc[0]
            mine = p.f[(p.f["oid"] == oid) & p.f["ok"] & p.f["dl"].notna()]
            if p.fli is None:  # no line table: the order's latest delivery
                dl = mine["dl"].max()
            else:
                fl = p.fli[p.fli["fid"].isin(set(mine["fid"])) & (p.fli["lid"] == l["lid"])]
                dl = mine[mine["fid"].isin(set(fl["fid"]))]["dl"].max()
            can = pd.notna(dl) and (now.tz_convert(p.zone).date() - dl.tz_convert(p.zone).date()).days <= 30
            unit = cents(l["net"] / l["quantity"]) + cents(l["tax"] / l["quantity"]) if l["quantity"] else 0.0
            ans[f] = ("yes" if can else "no") if what == "can_return" else (
                cents(unit - fee) if (can and what == "refund_to_payment") else (cents(unit) if can else 0.0))
        else:
            ans[f] = None
    return ans


FAMILIES = {"sales_tax": f_sales_tax, "monthly_close": f_monthly_close, "ship_speed": f_ship_speed,
            "new_vs_returning": f_new_vs_returning, "welcome_codes": f_welcome_codes,
            "refunds_scorecard": f_refunds_scorecard, "card_approvals": f_card_approvals, "sale_review": f_sale_review,
            "support_a": f_support, "support_b": f_support}


@functools.lru_cache(maxsize=2)
def _pack(pack_dir: str, zone_key: str) -> Pack:
    return Pack(pack_dir, ZoneInfo(zone_key))


def solve(task: pathlib.Path, mode: str) -> dict:
    q = (task / "question.md").read_text()
    family = task.name.split("_", 1)[1]
    fields = [f["name"] for f in json.loads((task / "key" / "answer_key.json").read_text())["fields"]]
    zone = tz_of(q)
    p = _pack(str((task / "pack").resolve()), zone.key)
    return FAMILIES[family](p, q, fields, p.tells(mode))

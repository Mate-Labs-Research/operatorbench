"""The tell solver on the real routine split: the same face-value analyst and the same tell switches (solver.py),
adapted to the routine families' fixed wording (PREREG.md) and to the real packs' columns.

R1 month-end sales summary ~ monthly_close; R2 sales tax ~ sales_tax; R3 shipping speed ~ ship_speed; R4 new and
returning ~ new_vs_returning (direct matches). R5 money back ~ refunds_scorecard and R6 discount codes ~ welcome_codes
are related families (money back, codes), not the same question; they are reported separately. R7 has no synthetic
counterpart and is not run.

Real packs have no refund_line_items or fulfillment_line_items. Where a figure needs them the analyst uses the closest
face-value column: product value refunded = subtotal less current subtotal, allocated to refund records by amount;
an order is fully sent when every fulfillment on it is believed taken and its status is Fulfilled.
Nothing here writes per-task values: real_runner.py aggregates.
"""

from __future__ import annotations

import datetime as dt
import functools
import json
import pathlib
import re
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from common import text
from solver import (CREDIT, PAID, Pack, cents, is_cancelled, is_paid, is_test, fulfillment_times, placed_in,
                    product_lines, slug)

TZ_WORDS = {"US Eastern": "America/New_York", "US Central": "America/Chicago", "US Mountain": "America/Denver",
            "US Pacific": "America/Los_Angeles", "Arizona": "America/Phoenix", "Pacific": "America/Los_Angeles",
            "Eastern": "America/New_York", "Central": "America/Chicago", "Mountain": "America/Denver",
            "UK": "Europe/London", "London": "Europe/London"}
OCT = (dt.date(2026, 10, 1), dt.date(2026, 10, 31))
NOW = pd.Timestamp("2026-12-01 12:00", tz="UTC")
STATE_CODES = {"alabama": "AL", "alaska": "AK", "arizona": "AZ", "arkansas": "AR", "california": "CA", "colorado": "CO",
               "connecticut": "CT", "delaware": "DE", "florida": "FL", "georgia": "GA", "hawaii": "HI", "idaho": "ID",
               "illinois": "IL", "indiana": "IN", "iowa": "IA", "kansas": "KS", "kentucky": "KY", "louisiana": "LA",
               "maine": "ME", "maryland": "MD", "massachusetts": "MA", "michigan": "MI", "minnesota": "MN",
               "mississippi": "MS", "missouri": "MO", "montana": "MT", "nebraska": "NE", "nevada": "NV",
               "new_hampshire": "NH", "new_jersey": "NJ", "new_mexico": "NM", "new_york": "NY", "north_carolina": "NC",
               "north_dakota": "ND", "ohio": "OH", "oklahoma": "OK", "oregon": "OR", "pennsylvania": "PA",
               "rhode_island": "RI", "south_carolina": "SC", "south_dakota": "SD", "tennessee": "TN", "texas": "TX",
               "utah": "UT", "vermont": "VT", "virginia": "VA", "washington": "WA", "west_virginia": "WV",
               "wisconsin": "WI", "wyoming": "WY", "district_of_columbia": "DC"}


def real_tz(q: str) -> ZoneInfo:
    for word in sorted(TZ_WORDS, key=len, reverse=True):
        if re.search(rf"\b{re.escape(word)}\b(?: time)?", q):
            return ZoneInfo(TZ_WORDS[word])
    return ZoneInfo("America/New_York")


def oct_orders(p: Pack, T, paid=True):
    o = p.o
    m = placed_in(p, *OCT) & ~is_test(p, T) & ~is_cancelled(p, T)
    if paid:
        m &= is_paid(p, T)
    return o[m]


def refunds_in(p: Pack, T, start=None, end=None):
    rf = p.rf
    if rf is None:
        return None
    rf = rf[~rf["rid"].isin(T.exch_refunds | T.kept_refunds)]
    if start is not None:
        d = rf["at"].dt.tz_convert(p.zone).dt.date
        rf = rf[(d >= start) & (d <= end)]
    return rf


def refunded_product_value(p: Pack, rf: pd.DataFrame) -> float:
    """Product value on the given refund records: each order's subtotal less current subtotal, shared across its
    refund records by amount."""
    if rf is None or not len(rf):
        return 0.0
    o = p.o
    all_rf = p.rf.groupby("oid")["amount"].sum()
    gone = (o["subtotal_price"] - o["current_subtotal_price"]).clip(lower=0) if "current_subtotal_price" in o else o["subtotal_price"] * 0
    total = 0.0
    for oid, amt in rf.groupby("oid")["amount"].sum().items():
        base = all_rf.get(oid, 0.0)
        share = (amt / base) if base > 0 else 0.0
        total += gone.get(oid, 0.0) * share
    return total


def r1(p: Pack, q: str, fields, T):
    sel = oct_orders(p, T)
    ids = set(sel["oid"])
    prod = product_lines(p, ids, T) if p.li is not None else None
    li = p.li[p.li["oid"].isin(ids)] if p.li is not None else None
    gross = prod["original_total"].sum() if prod is not None else 0.0
    disc = prod["disc"].sum() if prod is not None else 0.0
    keep = set(p.o.loc[~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T), "oid"])
    rf = refunds_in(p, T, *OCT)
    returns = refunded_product_value(p, rf[rf["oid"].isin(keep)]) if rf is not None else 0.0
    ship = p.ship_net.reindex(list(ids)).fillna(0.0).sum() if p.ship_net is not None else sel["total_shipping_price"].sum()
    gc = li.loc[li["giftcard"], "net"].sum() if li is not None else 0.0
    out = {}
    for f in fields:
        n = f.lower()
        if n in ("orders", "paid_orders"):
            out[f] = len(sel)
        elif "gross" in n:
            out[f] = cents(gross)
        elif n.startswith("discount"):
            out[f] = cents(disc)
        elif "return" in n:
            out[f] = cents(returns)
        elif "net" in n:
            out[f] = cents(gross - disc - returns)
        elif "shipping" in n:
            out[f] = cents(ship)
        elif "gift" in n:
            out[f] = cents(gc)
    return out


def r2(p: Pack, q: str, fields, T):
    sel = oct_orders(p, T)
    sel = sel[sel["shipping_province_code"].notna()]
    tax = sel["current_total_tax"] if "current_total_tax" in sel else sel["total_tax"]
    by = tax.groupby(sel["shipping_province_code"].astype(str)).sum()
    by = by[by.abs() > 0.004].sort_values(ascending=False)
    top = by.head(5)
    out = {}
    named = {}
    for f in fields:
        key = re.sub(r"_tax$", "", f.lower())
        if key in STATE_CODES:
            named[f] = STATE_CODES[key]
    for f, spec_type in fields.items():
        n = f.lower()
        if spec_type == "map":
            out[f] = {s: cents(v) for s, v in top.items()}
        elif f in named:
            out[f] = cents(by.get(named[f], 0.0))
        elif "other" in n:
            listed = set(named.values()) if named else set(top.index)
            out[f] = cents(by[[s for s in by.index if s not in listed]].sum())
        elif "total" in n or n.startswith("all_states"):
            out[f] = cents(by.sum())
    return out


def r3(p: Pack, q: str, fields, T):
    sel = oct_orders(p, T)
    if "requires_shipping" in sel:
        sel = sel[sel["requires_shipping"].astype(str).str.lower() == "true"]
    sel = sel[sel["source_name"].astype(str) != "pos"]
    f = fulfillment_times(p, T) if p.f is not None else None
    month_end = pd.Timestamp(dt.datetime(2026, 10, 31, 23, 59, 59, tzinfo=p.zone)).tz_convert("UTC")
    within = full_by_end = not_full_now = 0
    by = f.groupby("oid") if f is not None else {}
    for oid, day, fstat in zip(sel["oid"], sel["day"], sel["fulfillment_status"].astype(str).str.upper()):
        d, added = day, 0
        while added < 2:
            d += dt.timedelta(days=1)
            if d.weekday() < 5:
                added += 1
        deadline = pd.Timestamp(dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=p.zone)).tz_convert("UTC")
        g = by.get_group(oid) if f is not None and oid in by.groups else None
        whens = g["when"] if g is not None else pd.Series(dtype="datetime64[ns, UTC]")
        first = whens.min()
        if pd.notna(first) and first <= deadline:
            within += 1
        complete_status = fstat == "FULFILLED"
        all_taken = len(whens) > 0 and whens.notna().all()
        if complete_status and all_taken and whens.max() <= month_end:
            full_by_end += 1
        if not (complete_status and all_taken):
            not_full_now += 1
    out = {}
    for fname in fields:
        n = fname.lower()
        if "needing" in n:
            out[fname] = len(sel)
        elif "within" in n:
            out[fname] = within
        elif "not_fully" in n:
            out[fname] = not_full_now
        elif "fully_sent" in n:
            out[fname] = full_by_end
    return out


def r4(p: Pack, q: str, fields, T):
    o = p.o
    base = o[~is_test(p, T) & ~is_cancelled(p, T) & is_paid(p, T) & o["customer_id"].notna()]
    first = base.groupby("customer_id")["proc"].min()
    sel = base[(base["day"] >= OCT[0]) & (base["day"] <= OCT[1])]
    start = pd.Timestamp(dt.datetime(2026, 10, 1, tzinfo=p.zone)).tz_convert("UTC")
    is_new = sel["customer_id"].map(first) >= start
    prod = product_lines(p, sel["oid"], T) if p.li is not None else None
    val = prod.groupby("oid")["net"].sum() if prod is not None else sel.set_index("oid")["subtotal_price"]
    v = sel["oid"].map(val).fillna(0.0)
    return {"new_customers": int(sel.loc[is_new, "customer_id"].nunique()),
            "returning_customers": int(sel.loc[~is_new, "customer_id"].nunique()),
            "new_customer_product_sales": cents(v[is_new].sum()),
            "returning_customer_product_sales": cents(v[~is_new].sum())}


def r5(p: Pack, q: str, fields, T):
    keep = set(p.o.loc[~is_test(p, T), "oid"])
    tx = p.tx[p.tx["oid"].isin(keep) & (p.tx["kind"] == "REFUND") & (p.tx["status"] == "SUCCESS")]
    d = tx["at"].dt.tz_convert(p.zone).dt.date
    tx = tx[(d >= OCT[0]) & (d <= OCT[1])]
    if T.exch_refunds or T.kept_refunds:
        pass  # transactions carry no refund id; the note tells act on the product figure below
    credit = tx.loc[tx["gw"].isin(CREDIT), "amount"].sum()
    back = tx.loc[~tx["gw"].isin(CREDIT), "amount"].sum()
    rf = refunds_in(p, T, *OCT)
    rf = rf[rf["oid"].isin(keep)] if rf is not None else None
    for_products = 0.0
    if rf is not None and len(rf):
        o = p.o
        gone = (o["subtotal_price"] - o["current_subtotal_price"]).clip(lower=0)
        with_products = rf[rf["oid"].map(gone).fillna(0) > 0]
        for_products = with_products["amount"].sum()
    out = {}
    for f in fields:
        n = f.lower()
        if "total" in n:
            out[f] = cents(back + credit)
        elif "store_credit" in n:
            out[f] = cents(credit)
        elif "original" in n or "payment" in n:
            out[f] = cents(back)
        elif "orders" in n or n == "orders":
            out[f] = int(tx["oid"].nunique())
        elif "product" in n:
            out[f] = cents(for_products)
    return out


def r6(p: Pack, q: str, fields, T):
    m = re.search(r"were (.+?)\.\s", q)
    codes = []
    if m:
        codes = [c.strip(" ,") for c in re.split(r",\s*|\s+and\s+", m.group(1)) if c.strip(" ,")]
    sel = oct_orders(p, T)
    dc = text(sel["discount_codes"]) if "discount_codes" in sel else text(sel["discount_code"])
    da, al = p.t.get("discount_applications"), p.t.get("line_discount_allocations")
    res = {}
    for c in codes:
        hit = sel[dc.map(lambda s: c.lower() in [x.strip().lower() for x in s.split("|")])]
        amt = 0.0
        if da is not None and al is not None:
            apps = da[da["order_id"].astype(str).isin(set(hit["oid"])) & (text(da["code"]).str.lower() == c.lower())]
            keys = set(zip(apps["order_id"].astype(str), apps["index"].astype(str)))
            a = al[[(str(x), str(y)) in keys for x, y in zip(al["order_id"], al["discount_application_index"])]]
            amt = pd.to_numeric(a["amount"], errors="coerce").sum()
        res[c] = (len(hit), cents(amt))
    out = {}
    for f, spec_type in fields.items():
        n = f.lower()
        if spec_type == "map":
            out[f] = {c: (v[0] if "order" in n else v[1]) for c, v in res.items()}
            continue
        for c, v in res.items():
            if n.startswith(slug(c) + "_"):
                out[f] = v[0] if n.endswith("orders") else v[1]
    return out


REAL_FAMILIES = {"R1": r1, "R2": r2, "R3": r3, "R4": r4, "R5": r5, "R6": r6}
MATCH = {"R1": "monthly_close", "R2": "sales_tax", "R3": "ship_speed", "R4": "new_vs_returning",
         "R5": "refunds_scorecard (related)", "R6": "welcome_codes (related)"}


@functools.lru_cache(maxsize=1)
def _pack(pack_dir: str, zone_key: str) -> Pack:
    return Pack(pack_dir, ZoneInfo(zone_key))


def solve_real(task: pathlib.Path, family: str, mode: str) -> dict:
    q = (task / "question.md").read_text()
    key = json.loads((task / "key" / "answer_key.json").read_text())
    fields = {f["name"]: f["type"] for f in key["fields"]}
    zone = real_tz(q)
    p = _pack(str((task / "pack").resolve()), zone.key)
    return REAL_FAMILIES[family](p, q, fields, p.tells(mode))

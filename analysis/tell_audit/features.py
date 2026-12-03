"""Pack-level summary features for the realism classifier and the reviewer-tell table.

Every pack is cut to the same window before any feature is computed: orders created from 2026-09-01 to 2026-11-30
(UTC), the window every real routine pack holds in full (real packs add older orders only for some families, and
synthetic packs hold 15 months). Refunds, transactions, lines and fulfillments are those of the window's orders.
Features that need a column a pack lacks are NaN (23 real packs have no order notes; some real packs hold only the
tables their family needs).
"""

from __future__ import annotations

import math
import re
from collections import Counter

import numpy as np
import pandas as pd

from common import bool_col, text, utc
from rules import GEN

WINDOW = (pd.Timestamp("2026-09-01", tz="UTC"), pd.Timestamp("2026-11-30", tz="UTC"))
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                       "September", "October", "November", "December"], 1)}
MECH_NOTE = re.compile("|".join(p.pattern for p in (GEN["exchange_note"], GEN["retry_note"], GEN["adjust_note"],
                                                    GEN["never_shipped"], GEN["kept_note"], GEN["cancel_note"])), re.I)
PAID = {"PAID", "PARTIALLY_REFUNDED", "REFUNDED", "PARTIALLY_PAID"}
PROCESSORS = {"shopify_payments", "paypal", "gift_card", "shop_cash", "shopify_store_credit", "bogus", "stripe",
              "authorize_net", "shop_pay_installments", "afterpay", "klarna", "affirm", "amazon_payments", "sezzle",
              "cash"}


def _share(mask) -> float:
    mask = pd.Series(mask)
    return float(mask.mean()) if len(mask) else float("nan")


def _entropy_norm(values) -> float:
    c = Counter(values)
    n = sum(c.values())
    if n == 0 or len(c) < 2:
        return 0.0 if n else float("nan")
    h = -sum(v / n * math.log(v / n) for v in c.values())
    return h / math.log(len(c))


def _tags(o):
    return text(o["tags"]).map(lambda s: [x.strip() for x in re.split(r"\s*\|\s*|,\s*", s) if x.strip()])


def export_moment(readme: str) -> pd.Timestamp:
    m = re.search(r"export was taken \((\d{1,2}) ([A-Z][a-z]+) (\d{4})(?:, (\d{2}):(\d{2}) UTC)?\)", readme)
    if not m:
        return pd.Timestamp("2026-12-01 12:00", tz="UTC")
    d, mon, y, hh, mm = m.groups()
    return pd.Timestamp(year=int(y), month=MONTHS[mon], day=int(d), hour=int(hh or 12), minute=int(mm or 0), tz="UTC")


def window_orders(o: pd.DataFrame) -> pd.DataFrame:
    c = utc(o["created_at"])
    return o[(c >= WINDOW[0]) & (c < WINDOW[1])].copy()


def features(p: dict, readme: str = "") -> dict:
    """p: pack tables (common.load_pack). Returns a flat dict of features."""
    F = {}
    o_all = p["orders"]
    o = window_orders(o_all)
    n = len(o)
    ids = set(o["order_id"].astype(str))
    F["vol_orders_per_day"] = n / (WINDOW[1] - WINDOW[0]).days
    if n == 0:
        return F
    total = pd.to_numeric(o["total_price"], errors="coerce")
    F["price_aov_median_log"] = math.log10(max(1e-2, float(total[total > 0].median()))) if (total > 0).any() else np.nan
    F["price_cv"] = float(total.std() / total.mean()) if total.mean() else np.nan
    F["price_zero_share"] = _share(total == 0)
    fin = o["financial_status"].astype(str).str.upper()
    for s in ["PAID", "PARTIALLY_REFUNDED", "REFUNDED", "AUTHORIZED", "EXPIRED", "PENDING", "VOIDED", "PARTIALLY_PAID"]:
        F[f"fin_{s.lower()}_share"] = _share(fin == s)
    ful = o["fulfillment_status"].astype(str).str.upper()
    F["ostat_fulfilled_share"] = _share(ful == "FULFILLED")
    F["ostat_unfulfilled_share"] = _share(ful == "UNFULFILLED")
    F["ostat_partial_share"] = _share(ful.str.startswith("PARTIAL"))
    if "return_status" in o:
        F["ret_status_set_share"] = _share(~o["return_status"].astype(str).str.upper().isin(["NO_RETURN", "NONE", "NAN"]))
    F["cancel_share"] = _share(o["cancelled_at"].notna())
    F["test_flag_share"] = _share(bool_col(o["test"])) if "test" in o else np.nan
    F["edited_share"] = _share(bool_col(o["edited"])) if "edited" in o else np.nan
    cust = o["customer_id"].dropna().astype(str) if "customer_id" in o else pd.Series(dtype=str)
    F["customer_share"] = len(cust) / n
    if len(cust):
        vc = cust.value_counts()
        F["repeat_in_window_share"] = float((vc >= 2).mean())
    if "customer_number_of_orders" in o:
        cno = pd.to_numeric(o["customer_number_of_orders"], errors="coerce").dropna()
        if len(cno):
            F["cno_median"] = float(cno.median())
            F["cno_one_share"] = float((cno == 1).mean())
    # ---- text: order notes and tags
    if "note" in o:
        notes = text(o["note"]).str.strip()
        noted = notes[notes != ""]
        F["note_share"] = len(noted) / n
        if len(noted):
            vc = noted.value_counts()
            F["note_distinct_ratio"] = len(vc) / len(noted)
            F["note_top_share"] = float(vc.iloc[0] / len(noted))
            F["note_entropy"] = _entropy_norm(noted)
            F["note_len_median"] = float(noted.str.len().median())
            F["note_digit_share"] = _share(noted.str.contains(r"\d"))
            F["note_ref_share"] = _share(noted.str.contains(r"#\s?\d"))
            F["note_newline_share"] = _share(noted.str.contains("\n"))
    tags = _tags(o)
    flat = [t for ts in tags for t in ts]
    F["tag_share"] = _share(tags.map(len) > 0)
    F["tag_distinct_per_1k_log"] = math.log10(1 + 1000 * len(set(flat)) / n)
    if flat:
        vc = Counter(flat)
        tagged = int((tags.map(len) > 0).sum())
        F["tag_top_share"] = vc.most_common(1)[0][1] / tagged
        F["tags_per_tagged"] = len(flat) / tagged
        F["tag_entropy"] = _entropy_norm(flat)
        F["tag_space_share"] = float(np.mean([" " in t for t in flat]))
        F["tag_upper_share"] = float(np.mean([t.isupper() for t in flat]))
    src = o["source_name"].astype(str)
    F["src_distinct"] = src.nunique()
    F["src_web_share"] = _share(src == "web")
    F["src_numeric_share"] = _share(src.str.fullmatch(r"\d+"))
    F["src_draft_share"] = _share(src == "shopify_draft_order")
    F["src_pos_share"] = _share(src == "pos")
    # ---- numbering and timestamps
    names = o["name"].astype(str)
    F["num_name_hash_share"] = _share(names.str.fullmatch(r"#\d+"))
    num = pd.to_numeric(names.str.replace(r"\D", "", regex=True), errors="coerce").dropna().sort_values()
    if len(num) > 2:
        d = num.diff().dropna()
        d = d[d > 0]
        F["num_gap_share"] = _share(d > 1)
        F["num_gap_mean"] = float((d[d > 1] - 1).mean()) if (d > 1).any() else 0.0
        F["num_dup_share"] = 1 - num.nunique() / len(num)
    c = utc(o["created_at"])
    pr = utc(o["processed_at"])
    F["ts_sec0_share"] = _share(c.dt.second == 0)
    F["ts_dup_created_share"] = _share(c.duplicated(keep=False))
    F["ts_created_processed_diff_share"] = _share((c - pr).abs() > pd.Timedelta(seconds=60))
    F["ts_hour_entropy"] = _entropy_norm(c.dt.hour)
    F["ts_weekend_share"] = _share(c.dt.weekday >= 5)
    if "updated_at" in o:
        up = utc(o["updated_at"])
        F["ts_updated_lag_days_median"] = float(((up - c).dt.total_seconds() / 86400).median())
    if "closed_at" in o:
        F["ts_closed_share"] = _share(o["closed_at"].notna())
    exp = export_moment(readme)
    last = utc(o_all["created_at"]).max()
    F["ts_last_order_gap_hours"] = float((exp - last).total_seconds() / 3600)
    F["ts_last_order_sec0"] = float(last.second == 0)
    # ---- geography and currency
    cur = o["currency_code"].astype(str)
    home = cur.mode().iloc[0] if len(cur) else "USD"
    F["cur_non_usd"] = float(home != "USD")
    if "presentment_currency_code" in o:
        F["cur_presentment_foreign_share"] = _share(o["presentment_currency_code"].astype(str) != home)
    if "shipping_country_code" in o:
        sc = o["shipping_country_code"].dropna().astype(str)
        if len(sc):
            homec = sc.mode().iloc[0]
            F["geo_abroad_share"] = _share(sc != homec)
            F["geo_countries_distinct"] = sc.nunique()
    if "shipping_province_code" in o:
        sp = o["shipping_province_code"].dropna().astype(str)
        F["geo_province_blank_share"] = 1 - len(sp) / n
        if len(sp):
            vc = sp.value_counts()
            F["geo_provinces_distinct"] = len(vc)
            F["geo_top_province_share"] = float(vc.iloc[0] / len(sp))
    # ---- discounts and shipping
    if "discount_codes" in o:
        dc = text(o["discount_codes"])
        F["disc_code_share"] = _share(dc != "")
        codes = [x.strip() for s in dc for x in s.split("|") if x.strip()]
        F["disc_codes_per_1k_log"] = math.log10(1 + 1000 * len(set(codes)) / n)
    F["disc_order_share"] = _share(pd.to_numeric(o["total_discounts"], errors="coerce") > 0)
    shp = pd.to_numeric(o["total_shipping_price"], errors="coerce")
    F["ship_charged_share"] = _share(shp > 0)
    F["ship_distinct_prices_log"] = math.log10(1 + shp[shp > 0].nunique())
    F["tax_share"] = _share(pd.to_numeric(o["total_tax"], errors="coerce") > 0)
    sl = p.get("shipping_lines")
    if sl is not None:
        sl = sl[sl["order_id"].astype(str).isin(ids)]
        F["ship_titles_distinct"] = text(sl["title"]).nunique()
    ot = p.get("order_tax_lines")
    if ot is not None:
        ot = ot[ot["order_id"].astype(str).isin(ids)]
        F["tax_titles_distinct"] = text(ot["title"]).nunique()
    da = p.get("discount_applications")
    if da is not None:
        da = da[da["order_id"].astype(str).isin(ids)]
        F["disc_auto_titles_distinct"] = text(da.loc[da["code"].isna(), "title"]).nunique() if "code" in da else np.nan
        F["disc_apps_per_order"] = len(da) / n
    # ---- line items and catalog
    li = p.get("line_items")
    if li is not None:
        li = li[li["order_id"].astype(str).isin(ids)]
        if len(li):
            F["li_per_order"] = len(li) / n
            qty = pd.to_numeric(li["quantity"], errors="coerce")
            F["li_units_per_line"] = float(qty.mean())
            F["li_qty1_share"] = _share(qty == 1)
            key = li["product_id"].fillna(li["title"]).astype(str)
            F["cat_products_log"] = math.log10(1 + key.nunique())
            F["cat_products_per_100_orders"] = 100 * key.nunique() / n
            F["cat_top_product_share"] = float(key.value_counts().iloc[0] / len(key))
            F["cat_types_distinct"] = text(li["product_type"]).nunique()
            F["cat_type_blank_share"] = _share(text(li["product_type"]) == "")
            F["cat_title_words"] = float(text(li["title"]).str.split().map(len).mean())
            F["li_variant_blank_share"] = _share(text(li["variant_title"]).isin(["", "Default Title", "Default"]))
            F["li_sku_blank_share"] = _share(text(li["sku"]) == "") if "sku" in li else np.nan
            F["li_vendor_distinct"] = text(li["vendor"]).nunique()
            unit = pd.to_numeric(li["original_unit_price"], errors="coerce")
            cents = (unit * 100).round() % 100
            F["price_99_share"] = _share(cents.isin([99, 95]))
            F["price_00_share"] = _share(cents == 0)
            F["price_other_cents_share"] = _share(~cents.isin([0, 95, 99]))
            F["li_compare_at_share"] = _share(li["variant_compare_at_price"].notna()) if "variant_compare_at_price" in li else np.nan
            F["li_selling_plan_share"] = _share(li["selling_plan_name"].notna()) if "selling_plan_name" in li else np.nan
            F["li_no_shipping_share"] = _share(~bool_col(li["requires_shipping"])) if "requires_shipping" in li else np.nan
            F["li_untaxable_share"] = _share(~bool_col(li["taxable"])) if "taxable" in li else np.nan
    # ---- payments
    t = p.get("transactions")
    if t is not None:
        t = t[t["order_id"].astype(str).isin(ids)]
        if len(t):
            gw = text(t["gateway"])
            pay = t[t["kind"].isin(["SALE", "CAPTURE", "AUTHORIZATION"])]
            okpay = pay[pay["status"] == "SUCCESS"]
            F["txn_per_order"] = len(t) / n
            F["txn_failure_share"] = _share(t["status"] != "SUCCESS")
            F["txn_auth_share"] = _share(t["kind"] == "AUTHORIZATION")
            F["txn_error_codes_distinct"] = text(t["error_code"]).replace("", np.nan).nunique() if "error_code" in t else np.nan
            g = text(okpay["gateway"])
            F["gw_distinct"] = g.nunique()
            F["gw_shopify_share"] = _share(g == "shopify_payments")
            F["gw_manual_share"] = _share(~g.isin(PROCESSORS) & ~g.str.contains("Shop|Amazon|Faire|Walmart|eBay", case=False))
            F["gw_giftcard_share"] = _share(g == "gift_card")
            F["gw_named_mechanism"] = float(gw.map(lambda s: bool(GEN["replacement_gateway"].search(s))).any())
            F["txn_processed_blank_share"] = _share(t["processed_at"].isna()) if "processed_at" in t else np.nan
            rt = t[t["kind"] == "REFUND"]
            F["txn_refund_failed_share"] = _share(rt["status"] != "SUCCESS") if len(rt) else 0.0
    # ---- refunds
    r = p.get("refunds")
    if r is not None:
        r = r[r["order_id"].astype(str).isin(ids)]
        F["refund_order_share"] = r["order_id"].nunique() / n
        F["refunds_per_order"] = len(r) / n
        if len(r):
            amt = pd.to_numeric(r["amount"], errors="coerce")
            F["refund_zero_amount_share"] = _share(amt == 0)
            if "note" in r:
                rn = text(r["note"]).str.strip()
                noted = rn[rn != ""]
                F["refund_note_share"] = len(noted) / len(r)
                if len(noted):
                    vc = noted.value_counts()
                    F["refund_note_distinct_ratio"] = len(vc) / len(noted)
                    F["refund_note_top_share"] = float(vc.iloc[0] / len(noted))
                    F["refund_note_mech_share"] = _share(noted.map(lambda s: bool(MECH_NOTE.search(s))))
    # ---- fulfillments
    f = p.get("fulfillments")
    if f is not None:
        f = f[f["order_id"].astype(str).isin(ids)]
        if len(f):
            F["fulf_per_order"] = len(f) / n
            ok = f[f["status"].astype(str) == "SUCCESS"] if "status" in f else f
            tracked = ok[ok["tracking_company"].notna()] if "tracking_company" in ok else ok
            F["fulf_noscan_share"] = _share(tracked["in_transit_at"].isna() & tracked["delivered_at"].isna()) if len(tracked) else np.nan
            ds = text(ok["display_status"]).str.upper()
            F["fulf_delivered_share"] = _share(ds == "DELIVERED")
            F["fulf_in_transit_share"] = _share(ds == "IN_TRANSIT")
            F["fulf_display_distinct"] = ds.nunique()
            F["fulf_carriers_distinct"] = text(ok["tracking_company"]).replace("", np.nan).nunique() if "tracking_company" in ok else np.nan
            F["fulf_carrier_blank_share"] = _share(ok["tracking_company"].isna()) if "tracking_company" in ok else np.nan
            F["fulf_estimated_share"] = _share(ok["estimated_delivery_at"].notna()) if "estimated_delivery_at" in ok else np.nan
            F["fulf_multi_share"] = _share(ok.groupby("order_id").size() > 1) if len(ok) else np.nan
            first = utc(ok.groupby("order_id")["created_at"].min())
            oc = utc(o.set_index(o["order_id"].astype(str))["created_at"])
            lag = (first - oc.reindex(first.index.astype(str))).dt.total_seconds() / 3600
            lag = lag[lag >= 0]
            F["fulf_lag_hours_median_log"] = math.log10(1 + float(lag.median())) if len(lag) else np.nan
            F["fulf_sec0_share"] = _share(utc(ok["created_at"]).dt.second == 0)
            it, dl = utc(ok["in_transit_at"]), utc(ok["delivered_at"])
            tr = (dl - it).dt.total_seconds() / 86400
            tr = tr.dropna()
            F["fulf_transit_days_median"] = float(tr.median()) if len(tr) else np.nan
            if "tracking_number_count" in ok:
                F["fulf_tracking_count_zero_share"] = _share(pd.to_numeric(ok["tracking_number_count"], errors="coerce") == 0)
    return F


# features kept out of the classifier: they describe the pack's scope or column set, not the records
SCOPE_ONLY: set = set()

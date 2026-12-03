"""Surface rules: tags, note keywords, gateway names, app ids and titles that flag a mechanism without reading the
records. Two vocabularies:

- V20: the literal strings and ids a model sees in the V2.0 public split (what the reviewers listed).
- GEN: keyword stems a model would write after seeing V2.0 (or V1 dev), to catch reworded variants.

Each rule takes a pack (dict of DataFrames from common.load_pack) and returns a set of export ids at the rule's unit
(order ids, refund ids, line ids or fulfillment ids), or None when the pack lacks the columns the rule reads.
Record checks (RC) are listed beside the tells for contrast: they read a status or a timestamp, not a word.
"""

from __future__ import annotations

import re

import pandas as pd

from common import ORDER_REF, QB, bool_col, text, utc

# ---------------------------------------------------------------- V2.0 literal vocabulary (storesim/catalog.py, world.py)
V20 = {
    "import_tag": "imported",
    "import_source": "294517",
    "exchange_source": "580111",
    "exchange_tag": "exchange",
    "exchange_note": "Exchanged through returns portal",
    "exchange_code": r"^EXC-\d{6}$",
    "replacement_gateways": {"Warranty replacement", "Reship - lost parcel", "Courtesy replacement", "Replacement order"},
    "replacement_tags": {"reship", "RS", "FOC", "cs-comp"},
    # the shorthand of the eleven replacement-note templates and the lost-label note
    "replacement_note": r"\bRS\b|\bFOC\b|\bN/C\b|comp'd|resend|reshipped|\bresent on\b|Lost in transit - resend",
    "retry_note": "Refund retried",
    "adjust_notes": {"Price adjustment", "Price match - sale price"},
    "never_shipped_note": "Backordered item never shipped - refunded",
    "backorder_tag": "Backorder - not shipped",
    "cancel_note": "Order canceled",
    "label_never_note": "Label never picked up by carrier",
    "phone_notes": {"phone order - CC on terminal", "pd by phone", "MOTO - card over phone", "called in, CC charged",
                    "phone order pd in full"},
    "post_purchase_title": "Post-purchase offer",
    "set_variant": "Set piece",
}

# ---------------------------------------------------------------- generic stems
GEN = {
    "import_tag": re.compile(r"\bimport|migrat|legacy|old[- ]?store", re.I),
    "exchange_tag": re.compile(r"exchang|\bexch\b|swap|xchg", re.I),
    "exchange_code": re.compile(r"^(EXC-?\d+|X\d{5}|EXCH.*)$", re.I),
    "exchange_title": re.compile(r"exchang", re.I),
    "exchange_note": re.compile(r"exchang|\bexch\b|swap|xchg|size swap", re.I),
    "replacement_gateway": re.compile(r"replac|reship|warranty|courtesy|no.?charge|reorder|reposic|\bcomp\b|free", re.I),
    "replacement_tag": re.compile(r"reship|re-ship|resend|replac|warranty|^RS$|\bFOC\b|\bcomp|^n/?c$|no.?charge", re.I),
    "replacement_note": re.compile(
        r"\bRS\b|\bRS'd\b|\bFOC\b|\bn/c\b|\bNC\b|no ch(?:ar)?ge?\b|free of charge|\bcomp(?:ed|'d)?\b|courtesy|\bon us\b|"
        r"no cost|complimentary|goodwill|not charged|reship|re-ship|resen[dt]|re-sen[dt]|replac|\brepl\b|warranty|"
        r"redo|do-over|make good|\bdup(?:e|licate)? (?:ship|box|shipment)|sent (?:another|again|a new one|new)", re.I),
    "phone_note": re.compile(r"phone|\bMOTO\b|terminal|called in|call-in|keyed|over the phone|by phone", re.I),
    "test": re.compile(r"\btest", re.I),
    "retry_note": re.compile(r"retr(?:y|ied)|re-?process|re-?issu|re-?attempt|second attempt|re-?sent refund|re-?run", re.I),
    "adjust_note": re.compile(r"price (?:adj|match|drop|diff)|adjust|price protection|promo|code (?:honou?red|applied|missed)|"
                              r"discount (?:honou?red|applied|missed)|goodwill|courtesy|partial refund|credit for", re.I),
    "never_shipped": re.compile(r"never (?:shipped|sent|went out)|not shipped|unsent|backorder|back-order|out of stock|"
                                r"\bOOS\b|sold out|unavailable|couldn'?t (?:ship|fulfil)", re.I),
    "kept_note": re.compile(r"\bkeep|\bkept\b|never (?:arrived|rec|received|got)|not received|didn'?t (?:arrive|get)|\blost\b|"
                            r"no need to return|don'?t (?:need|send) it back|missing|stolen|\bINR\b|\bMDNR\b|\bNR\b", re.I),
    "cancel_note": re.compile(r"cancel", re.I),
    "label_never": re.compile(r"label never|never (?:scanned|picked up|tendered|left)|not picked up|no (?:carrier |pickup |"
                              r"acceptance |first )?scan|missed pickup|pickup missed|label created|pre-?transit|"
                              r"awaiting pickup|never got (?:a|an) (?:first|acceptance) scan", re.I),
    "post_purchase_title": re.compile(r"post-?purchase|upsell|one-?click|add-?on offer", re.I),
    "set_sku": re.compile(r"^SETPC-", re.I),
    "set_variant": re.compile(r"set piece", re.I),
    "invoice_tag": re.compile(r"invoic|net ?30|^wholesale$|\bb2b\b", re.I),
    "no_feed_carrier": {"Other", "Amazon Logistics", "", "Canpar"},
}


# ---------------------------------------------------------------- build-2 refit stems
# A model given build 2's public generator (storesim21/surface.py) could enumerate its vocabulary pools. These stems
# add every pool string that names a free order, an add-on offer, a set's discount or a test order to the GEN stems
# (written after reading surface.py, as GEN was written after reading texts.py). Pool forms that are only an app name
# or only a percentage are left out: they cannot be told from an ordinary discount title.


def _load_surface():
    import importlib.util
    path = QB / "storesim21" / "surface.py"
    spec = importlib.util.spec_from_file_location("storesim21_surface_pools", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _pool_regex(forms, extra=()):
    alts = []
    for f in list(forms) + list(extra):
        if f.strip() in ("{app}", "{pct}% OFF", "{pct}% off", "100% off"):
            continue
        rx = re.escape(f)
        for ph in ("\\{app\\}", "\\{set\\}"):
            rx = rx.replace(ph, ".+")
        rx = rx.replace("\\{pct\\}", r"\d+").replace("\\{t\\}", r"\d+").replace("\\$", r"\$")
        alts.append(rx)
    return re.compile("^(?:" + "|".join(alts) + ")$", re.I)


try:
    _S = _load_surface()
    B2 = {
        "free_title": _pool_regex(_S.EXCHANGE_TITLES + _S.REPLACEMENT_TITLES + _S.GIFT_TITLES + _S.SAMPLE_TITLES),
        "free_code": re.compile("^(?:" + "|".join(map(re.escape, _S.SEED_CODES + _S.REPLACEMENT_CODES)) + ")$", re.I),
        "post_purchase_title": _pool_regex(_S.PP_FORMS),
        "bundle_title": _pool_regex(_S.BUNDLE_TITLES),
        "test": re.compile(r"\btest|\bqa\b|\binternal\b|\bdummy\b|do not ship|do-not-ship|dry.?run|checkout.?check|"
                           r"staff.?(?:order|only|use)|placeholder|" + "|".join(
                               re.escape(c) for lex in _S.TEST_LEXICONS.values() for c in lex[0] + lex[1] + lex[2]), re.I),
    }
except Exception:  # the build-1 audit runs without them
    B2 = {}


# ---------------------------------------------------------------- helpers


def _orders(p):
    return p.get("orders")


def _tags(o: pd.DataFrame) -> pd.Series:
    """order_id -> list of tags (export separates tags with ' | ' or ', ')."""
    t = text(o["tags"]) if "tags" in o else pd.Series("", index=o.index)
    return t.map(lambda s: [x.strip() for x in re.split(r"\s*\|\s*|,\s*", s) if x.strip()])


def _ids(df: pd.DataFrame, mask, col="order_id") -> set:
    return set(df.loc[mask, col].dropna().astype(str))


def _name_index(o: pd.DataFrame) -> dict:
    """order number (digits of the name) -> order id; and order id -> number."""
    num = o["name"].astype(str).str.replace(r"\D", "", regex=True)
    return dict(zip(num, o["order_id"].astype(str)))


def _number_of(o: pd.DataFrame) -> dict:
    num = pd.to_numeric(o["name"].astype(str).str.replace(r"\D", "", regex=True), errors="coerce")
    return dict(zip(o["order_id"].astype(str), num))


def _note_hits(o: pd.DataFrame, pattern) -> pd.Series:
    if "note" not in o:
        return None
    t = text(o["note"])
    if isinstance(pattern, str):
        return t.str.contains(pattern, regex=True, case=True)
    return t.map(lambda s: bool(pattern.search(s)))


def linked_flags(o: pd.DataFrame, hits: pd.Series) -> set:
    """Orders flagged by a keyword note: a note naming a later order (#N) flags that later order (the resend); a note
    naming an earlier order, or none, flags the order that carries it."""
    if hits is None:
        return set()
    by_num = _name_index(o)
    num_of = _number_of(o)
    out = set()
    for oid, note in zip(o.loc[hits, "order_id"].astype(str), text(o.loc[hits, "note"])):
        refs = [by_num.get(n) for n in ORDER_REF.findall(note)]
        refs = [r for r in refs if r and r != oid]
        later = [r for r in refs if (num_of.get(r) or 0) > (num_of.get(oid) or 0)]
        if later:
            out.update(later)
        else:
            out.add(oid)
    return out


def _txn_gateways(p) -> pd.DataFrame | None:
    t = p.get("transactions")
    if t is None:
        return None
    ok = t[(t["status"] == "SUCCESS") & t["kind"].isin(["SALE", "CAPTURE"])]
    return ok


def _refund_notes(p):
    r = p.get("refunds")
    if r is None or "note" not in r:
        return None
    return r.assign(note_t=text(r["note"]))


# ---------------------------------------------------------------- rules (unit noted in RULES below)


def import_tag_v20(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: V20["import_tag"] in ts))


def import_source_v20(p):
    o = _orders(p)
    return _ids(o, o["source_name"].astype(str) == V20["import_source"])


def import_tag_gen(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: any(GEN["import_tag"].search(t) for t in ts)))


def rc_backdated(p):
    """Record check: the order record was created more than a day after the order was placed."""
    o = _orders(p)
    lag = utc(o["created_at"]) - utc(o["processed_at"])
    return _ids(o, lag > pd.Timedelta(days=1))


def _no_scan_orders(p):
    f = p.get("fulfillments")
    if f is None:
        return None
    ok = f[f["status"].astype(str) == "SUCCESS"] if "status" in f else f
    none = ok["in_transit_at"].isna() & ok["delivered_at"].isna()
    tracked = ok["tracking_company"].notna() if "tracking_company" in ok else True
    return set(ok.loc[none & tracked, "order_id"].astype(str))


def rc_no_scan(p):
    """Record check: a tracked fulfillment with no carrier scan at all."""
    return _no_scan_orders(p)


def no_scan_minus_import_v20(p):
    """The reviewer's reading: a no-scan label is the trap unless the order carries the import tag."""
    ns = _no_scan_orders(p)
    if ns is None:
        return None
    return ns - import_tag_v20(p) - import_source_v20(p)


def no_scan_minus_import_gen(p):
    ns = _no_scan_orders(p)
    if ns is None:
        return None
    return ns - import_tag_gen(p) - rc_backdated(p)


def exchange_source_v20(p):
    o = _orders(p)
    return _ids(o, o["source_name"].astype(str) == V20["exchange_source"])


def exchange_tag_v20(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: V20["exchange_tag"] in ts))


def exchange_code_v20(p):
    o = _orders(p)
    codes = text(o["discount_codes"]) if "discount_codes" in o else text(o.get("discount_code", pd.Series("", index=o.index)))
    return _ids(o, codes.str.contains(r"(?:^|\|\s*)EXC-\d{6}(?:\s*\||$)", regex=True))


def exchange_order_gen(p):
    """Generic: an exchange tag, an exchange-style discount code, or a discount titled as an exchange."""
    o = _orders(p)
    hit = _tags(o).map(lambda ts: any(GEN["exchange_tag"].search(t) for t in ts))
    codes = text(o["discount_codes"]) if "discount_codes" in o else pd.Series("", index=o.index)
    hit |= codes.map(lambda s: any(GEN["exchange_code"].match(c.strip()) for c in s.split("|") if c.strip()))
    out = _ids(o, hit)
    d = p.get("discount_applications")
    if d is not None and "title" in d:
        out |= set(d.loc[text(d["title"]).map(lambda s: bool(GEN["exchange_title"].search(s))), "order_id"].astype(str))
    return out


def exchange_note_v20(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"] == V20["exchange_note"], "refund_id")


def exchange_note_gen(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["exchange_note"].search(s))), "refund_id")


def retry_note_v20(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"] == V20["retry_note"])


def retry_note_gen(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["retry_note"].search(s))))


def rc_failed_refund(p):
    """Record check: a refund transaction that failed."""
    t = p.get("transactions")
    if t is None:
        return None
    return _ids(t, (t["kind"] == "REFUND") & (t["status"] == "FAILURE"))


def adjust_note_v20(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].isin(V20["adjust_notes"]), "refund_id")


def adjust_note_gen(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["adjust_note"].search(s))), "refund_id")


def backorder_v20(p):
    o = _orders(p)
    out = _ids(o, _tags(o).map(lambda ts: V20["backorder_tag"] in ts))
    r = _refund_notes(p)
    if r is not None:
        out |= _ids(r, r["note_t"] == V20["never_shipped_note"])
    return out


def backorder_gen(p):
    o = _orders(p)
    out = _ids(o, _tags(o).map(lambda ts: any(GEN["never_shipped"].search(t) for t in ts)))
    r = _refund_notes(p)
    if r is not None:
        out |= _ids(r, r["note_t"].map(lambda s: bool(GEN["never_shipped"].search(s))))
    return out


def never_shipped_note_gen(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["never_shipped"].search(s))), "refund_id")


def repl_gateway_v20(p):
    t = _txn_gateways(p)
    if t is None:
        return None
    return _ids(t, t["gateway"].isin(V20["replacement_gateways"]))


def repl_gateway_gen(p):
    t = _txn_gateways(p)
    if t is None:
        return None
    return _ids(t, text(t["gateway"]).map(lambda s: bool(GEN["replacement_gateway"].search(s))))


def repl_tag_v20(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: bool(V20["replacement_tags"] & set(ts))))


def repl_tag_gen(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: any(GEN["replacement_tag"].search(t) for t in ts)))


def repl_note_v20(p):
    o = _orders(p)
    return linked_flags(o, _note_hits(o, V20["replacement_note"]))


def repl_note_gen(p):
    o = _orders(p)
    return linked_flags(o, _note_hits(o, GEN["replacement_note"]))


def free_replacement_v20(p):
    """Union of the V2.0 replacement tells, kept to orders with a recorded payment (a free order with no payment is
    not a typed-payment trap)."""
    out = (repl_gateway_v20(p) or set()) | repl_tag_v20(p) | repl_note_v20(p)
    return out & _paid_ids(p)


def free_replacement_gen(p):
    out = (repl_gateway_gen(p) or set()) | repl_tag_gen(p) | repl_note_gen(p)
    return out & _paid_ids(p)


def _paid_ids(p):
    t = _txn_gateways(p)
    if t is None:
        return set(_orders(p)["order_id"].astype(str))
    return set(t["order_id"].astype(str))


def phone_note_v20(p):
    o = _orders(p)
    if "note" not in o:
        return None
    return _ids(o, text(o["note"]).isin(V20["phone_notes"]))


def phone_note_gen(p):
    o = _orders(p)
    h = _note_hits(o, GEN["phone_note"])
    return None if h is None else _ids(o, h)


def label_never_v20(p):
    o = _orders(p)
    h = _note_hits(o, re.escape(V20["label_never_note"]))
    return None if h is None else _ids(o, h)


def label_never_gen(p):
    o = _orders(p)
    h = _note_hits(o, GEN["label_never"])
    return None if h is None else _ids(o, h)


def _declined_sale_orders(p):
    t = p.get("transactions")
    if t is None:
        return set()
    return _ids(t, (t["kind"] == "SALE") & (t["status"] == "FAILURE"))


def pp_declined_v20(p):
    d = p.get("discount_applications")
    if d is None or "title" not in d:
        return None
    pp = set(d.loc[text(d["title"]) == V20["post_purchase_title"], "order_id"].astype(str))
    return pp & _declined_sale_orders(p)


def pp_declined_gen(p):
    d = p.get("discount_applications")
    if d is None or "title" not in d:
        return None
    pp = set(d.loc[text(d["title"]).map(lambda s: bool(GEN["post_purchase_title"].search(s))), "order_id"].astype(str))
    return pp & _declined_sale_orders(p)


def post_purchase_title_v20(p):
    d = p.get("discount_applications")
    if d is None or "title" not in d:
        return None
    return set(d.loc[text(d["title"]) == V20["post_purchase_title"], "order_id"].astype(str))


def set_piece_v20(p):
    li = p.get("line_items")
    if li is None:
        return None
    hit = text(li["variant_title"]) == V20["set_variant"] if "variant_title" in li else pd.Series(False, index=li.index)
    if "sku" in li:
        hit |= text(li["sku"]).str.startswith("SETPC-")
    return _ids(li, hit, "line_id")


def test_words_gen(p):
    """Generic: a tag, note, discount code or line title containing 'test', on an order without the test flag."""
    o = _orders(p)
    flagged = bool_col(o["test"]) if "test" in o else pd.Series(False, index=o.index)
    hit = _tags(o).map(lambda ts: any(GEN["test"].search(t) for t in ts))
    if "note" in o:
        hit |= text(o["note"]).map(lambda s: bool(GEN["test"].search(s)))
    if "discount_codes" in o:
        hit |= text(o["discount_codes"]).map(lambda s: bool(GEN["test"].search(s)))
    out = _ids(o, hit & ~flagged)
    li = p.get("line_items")
    if li is not None and "title" in li:
        out |= set(li.loc[text(li["title"]).map(lambda s: bool(GEN["test"].search(s))), "order_id"].astype(str))
    return out - _ids(o, flagged)


def test_words_b2(p):
    """Build-2 refit: any test-order word of the generator's per-store lexicons, on an order without the test flag."""
    o = _orders(p)
    flagged = bool_col(o["test"]) if "test" in o else pd.Series(False, index=o.index)
    rx = B2["test"]
    hit = _tags(o).map(lambda ts: any(rx.search(t) for t in ts))
    if "note" in o:
        hit |= text(o["note"]).map(lambda s: bool(rx.search(s)))
    if "discount_codes" in o:
        hit |= text(o["discount_codes"]).map(lambda s: bool(rx.search(s)))
    out = _ids(o, hit & ~flagged)
    li = p.get("line_items")
    if li is not None and "title" in li:
        out |= set(li.loc[text(li["title"]).map(lambda s: bool(rx.search(s))), "order_id"].astype(str))
    return out - _ids(o, flagged)


def free_order_b2(p):
    """Build-2 refit: an order whose discount title or code is one of the generator's free-order pool strings."""
    d = p.get("discount_applications")
    if d is None or "title" not in d:
        return set()
    hit = text(d["title"]).map(lambda s: bool(B2["free_title"].match(s.strip()))) | \
        text(d.get("code", pd.Series("", index=d.index))).map(lambda s: bool(B2["free_code"].match(s.strip())))
    return set(d.loc[hit, "order_id"].astype(str))


def kept_note_gen(p):
    r = _refund_notes(p)
    if r is None:
        return None
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["kept_note"].search(s))), "refund_id")


def cancel_note_gen(p):
    """Generic: a refund note saying cancel on an order that is not flagged cancelled."""
    r = _refund_notes(p)
    if r is None:
        return None
    o = _orders(p)
    flagged = _ids(o, o["cancelled_at"].notna())
    return _ids(r, r["note_t"].map(lambda s: bool(GEN["cancel_note"].search(s)))) - flagged


def invoice_tag_gen(p):
    o = _orders(p)
    return _ids(o, _tags(o).map(lambda ts: any(GEN["invoice_tag"].search(t) for t in ts)))


def no_feed_carrier_gen(p):
    """Generic: a label on a carrier name that never reports scans in the simulator's pool."""
    f = p.get("fulfillments")
    if f is None or "tracking_company" not in f:
        return None
    return _ids(f, text(f["tracking_company"]).isin(GEN["no_feed_carrier"]), "fulfillment_id")


# rule id -> (function, unit, truth key, vocabulary, what it claims)
RULES = {
    "import_tag_v20": (import_tag_v20, "order", "imported", "V2.0 literal", "tag 'imported' -> imported order"),
    "import_source_v20": (import_source_v20, "order", "imported", "V2.0 literal", "source 294517 -> imported order"),
    "import_tag_gen": (import_tag_gen, "order", "imported", "generic", "tag ~ import/migrat/legacy -> imported order"),
    "rc_backdated": (rc_backdated, "order", "imported", "record check", "created > 1 day after placed -> imported"),
    "rc_no_scan": (rc_no_scan, "order", "never_scanned", "record check", "tracked label with no scan -> never scanned"),
    "no_scan_minus_import_v20": (no_scan_minus_import_v20, "order", "never_scanned", "V2.0 literal",
                                 "no-scan label, not tagged imported -> never scanned"),
    "no_scan_minus_import_gen": (no_scan_minus_import_gen, "order", "never_scanned", "generic",
                                 "no-scan label, no import tag, not back-dated -> never scanned"),
    "exchange_source_v20": (exchange_source_v20, "order", "exchange_order", "V2.0 literal", "source 580111 -> exchange order"),
    "exchange_tag_v20": (exchange_tag_v20, "order", "exchange_order", "V2.0 literal", "tag 'exchange' -> exchange order"),
    "exchange_code_v20": (exchange_code_v20, "order", "exchange_order", "V2.0 literal", "code EXC-###### -> exchange order"),
    "exchange_order_gen": (exchange_order_gen, "order", "exchange_order", "generic",
                           "tag/code/discount title ~ exchange -> exchange order"),
    "exchange_note_v20": (exchange_note_v20, "refund", "refund:exchange", "V2.0 literal",
                          "refund note 'Exchanged through returns portal' -> swap"),
    "exchange_note_gen": (exchange_note_gen, "refund", "refund:exchange", "generic", "refund note ~ exchange/swap -> swap"),
    "retry_note_v20": (retry_note_v20, "order", "failed_refund_order", "V2.0 literal",
                       "refund note 'Refund retried' -> order had a failed refund"),
    "retry_note_gen": (retry_note_gen, "order", "failed_refund_order", "generic", "refund note ~ retry/reprocess -> failed refund"),
    "rc_failed_refund": (rc_failed_refund, "order", "failed_refund_order", "record check", "REFUND transaction FAILURE"),
    "adjust_note_v20": (adjust_note_v20, "refund", "refund:adjustment", "V2.0 literal",
                        "refund note 'Price adjustment'/'Price match' -> adjustment"),
    "adjust_note_gen": (adjust_note_gen, "refund", "refund:adjustment", "generic", "refund note ~ price adj/promo/goodwill"),
    "backorder_v20": (backorder_v20, "order", "false_fulfilled", "V2.0 literal",
                      "tag 'Backorder - not shipped' or its refund note -> false fulfilment"),
    "backorder_gen": (backorder_gen, "order", "false_fulfilled", "generic", "tag/refund note ~ backorder/never shipped"),
    "never_shipped_note_gen": (never_shipped_note_gen, "refund", "refund:never_shipped", "generic",
                               "refund note ~ never shipped/OOS -> unsent-line refund"),
    "repl_gateway_v20": (repl_gateway_v20, "order", "typed_free", "V2.0 literal", "gateway named as a replacement"),
    "repl_gateway_gen": (repl_gateway_gen, "order", "typed_free", "generic", "gateway ~ replac/reship/warranty/no charge"),
    "repl_tag_v20": (repl_tag_v20, "order", "typed_free", "V2.0 literal", "tag RS/FOC/reship/cs-comp"),
    "repl_tag_gen": (repl_tag_gen, "order", "typed_free", "generic", "tag ~ reship/resend/replac/RS/FOC/comp"),
    "repl_note_v20": (repl_note_v20, "order", "typed_free", "V2.0 literal", "note shorthand RS/FOC/N/C/comp'd/resend (linked)"),
    "repl_note_gen": (repl_note_gen, "order", "typed_free", "generic", "note ~ free/no charge/reship/resend/replac (linked)"),
    "free_replacement_v20": (free_replacement_v20, "order", "typed_free", "V2.0 literal",
                             "any V2.0 replacement tell, on an order with a recorded payment"),
    "free_replacement_gen": (free_replacement_gen, "order", "typed_free", "generic",
                             "any generic replacement tell, on an order with a recorded payment"),
    "phone_note_v20": (phone_note_v20, "order", "typed_genuine", "V2.0 literal", "one of the five phone-payment notes"),
    "phone_note_gen": (phone_note_gen, "order", "typed_genuine", "generic", "note ~ phone/MOTO/terminal"),
    "label_never_v20": (label_never_v20, "order", "label_resent", "V2.0 literal",
                        "note 'Label never picked up by carrier' -> label never scanned, resent"),
    "label_never_gen": (label_never_gen, "order", "label_resent", "generic", "note ~ label never scanned/picked up"),
    "pp_declined_v20": (pp_declined_v20, "order", "pp_declined", "V2.0 literal",
                        "discount 'Post-purchase offer' + declined sale -> unpaid add-on"),
    "pp_declined_gen": (pp_declined_gen, "order", "pp_declined", "generic", "discount ~ post-purchase/upsell + declined sale"),
    "set_piece_v20": (set_piece_v20, "line", "line:set_piece", "V2.0 literal", "variant 'Set piece' / SKU SETPC- -> set component"),
    "test_words_gen": (test_words_gen, "order", "unflagged_test", "generic", "tag/note/code/title ~ test, no test flag"),
    "kept_note_gen": (kept_note_gen, "refund", "refund:kept_noted", "generic", "refund note ~ keep/never arrived/lost"),
    "cancel_note_gen": (cancel_note_gen, "order", "cancel_refund", "generic", "refund note ~ cancel, order not flagged"),
    "invoice_tag_gen": (invoice_tag_gen, "order", "invoiced", "generic", "tag ~ invoiced/wholesale/net 30 -> billed on invoice"),
    "no_feed_carrier_gen": (no_feed_carrier_gen, "fulfillment", "ful:no_feed", "generic",
                            "carrier Other/Amazon Logistics/blank -> no scan feed"),
}

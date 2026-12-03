"""Part 1: reviewer-named tells and one surface rule per mechanism, V2.0 vs V1 (simulator truth) and real packs
(fire rates, task-level presence from the mechanism catalogue, and orders the builders' derivations name).

    venv/bin/python analysis/tell_audit/part1_rule_tells.py
Reads the scan cache (scan_packs.py). Writes results/part1_rules.csv, results/part1_reviewer_tells.csv and
results/part1_support_texts.json. Real figures are pooled or quantiles over packs.
"""

from __future__ import annotations

import collections
import itertools
import json
import pathlib
import pickle
import re
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import CACHE, QB, RESULTS, V1_BANK, V20_BANK, read_table  # noqa: E402
from rules import RULES  # noqa: E402

# rule -> (derivation category, catalogue type) for the real packs
REAL_MAP = {
    "free_replacement_v20": ("typed_free", "manual_payment_not_money"), "free_replacement_gen": ("typed_free", "manual_payment_not_money"),
    "repl_gateway_v20": ("typed_free", "manual_payment_not_money"), "repl_gateway_gen": ("typed_free", "manual_payment_not_money"),
    "repl_tag_v20": ("typed_free", "manual_payment_not_money"), "repl_tag_gen": ("typed_free", "manual_payment_not_money"),
    "repl_note_v20": ("typed_free", "manual_payment_not_money"), "repl_note_gen": ("typed_free", "manual_payment_not_money"),
    "phone_note_v20": ("typed_genuine", "manual_payment_real_money"), "phone_note_gen": ("typed_genuine", "manual_payment_real_money"),
    "exchange_source_v20": ("exchange", "exchange_order_marked_paid"), "exchange_tag_v20": ("exchange", "exchange_order_marked_paid"),
    "exchange_code_v20": ("exchange", "exchange_order_marked_paid"), "exchange_order_gen": ("exchange", "exchange_order_marked_paid"),
    "exchange_note_v20": ("exchange", "exchange_recorded_as_refund"), "exchange_note_gen": ("exchange", "exchange_recorded_as_refund"),
    "retry_note_v20": ("failed_refund", "failed_refund"), "retry_note_gen": ("failed_refund", "failed_refund"),
    "rc_failed_refund": ("failed_refund", "failed_refund"),
    "rc_no_scan": ("never_scanned", "label_never_scanned"), "no_scan_minus_import_v20": ("never_scanned", "label_never_scanned"),
    "no_scan_minus_import_gen": ("never_scanned", "label_never_scanned"),
    "label_never_v20": ("never_scanned", "label_never_scanned"), "label_never_gen": ("never_scanned", "label_never_scanned"),
    "backorder_v20": ("false_fulfilment", "false_fulfilment"), "backorder_gen": ("false_fulfilment", "false_fulfilment"),
    "never_shipped_note_gen": (None, "unsent_items_refunded"),
    "import_tag_v20": ("imported", "late_synced_or_imported"), "import_source_v20": ("imported", "late_synced_or_imported"),
    "import_tag_gen": ("imported", "late_synced_or_imported"), "rc_backdated": ("imported", "late_synced_or_imported"),
    "test_words_gen": ("test", "unflagged_test_order"),
    "adjust_note_v20": ("adjustment", "price_adjustment_refund"), "adjust_note_gen": ("adjustment", "price_adjustment_refund"),
    "cancel_note_gen": ("cancel_as_refund", "cancel_as_refund"), "kept_note_gen": ("kept", "refund_without_return"),
    "pp_declined_v20": ("unpaid_addition", "unpaid_addition"), "pp_declined_gen": ("unpaid_addition", "unpaid_addition"),
    "set_piece_v20": ("set_components", "set_components"), "invoice_tag_gen": ("invoiced", "invoiced_partner_order"),
    "no_feed_carrier_gen": (None, "carrier_no_scan_feed"),
}


def pr(rows, rid):
    f = t = tp = 0
    per = []
    for r in rows:
        h = r["hits"][rid]
        if h is None:
            continue
        f += h["flagged"]
        t += h["truth"]
        tp += h["tp"]
        if h["truth"]:
            per.append(h["tp"] / h["truth"])
    return {"flagged": f, "truth": t, "tp": tp, "precision": tp / f if f else np.nan, "recall": tp / t if t else np.nan,
            "worlds_with_truth": len(per), "fires_per_1k": 1000 * f / max(1, sum(r["raw"]["n_orders"] for r in rows))}


def real_rule(real, rid, cat_tasks):
    app = [r for r in real if r["hits"][rid] is not None]
    if not app:
        return {}
    per1k = np.array([1000 * r["hits"][rid]["flagged"] / max(1, r["raw"]["n_orders"]) for r in app])
    out = {"real_packs": len(app), "real_packs_firing": int((per1k > 0).sum()),
           "real_median_per_1k": float(np.median(per1k)), "real_p90_per_1k": float(np.percentile(per1k, 90))}
    cat, ctype = REAL_MAP.get(rid, (None, None))
    if cat:
        n = sum(r["hits"][rid]["named_n"].get(cat, 0) for r in app)
        h = sum(r["hits"][rid]["named_hit"].get(cat, 0) for r in app)
        tasks = sum(1 for r in app if r["hits"][rid]["named_n"].get(cat, 0))
        out.update({"named_orders": n, "named_orders_flagged": h, "named_recall": h / n if n else np.nan,
                    "named_tasks": tasks})
    if ctype:
        present = cat_tasks.get(ctype, set())
        known = [r for r in app if r["id"] in cat_tasks["_all"]]
        pos = [r for r in known if r["id"] in present]
        neg = [r for r in known if r["id"] not in present]
        out.update({"catalog_type": ctype, "tasks_with_type": len(pos),
                    "fires_where_present": float(np.mean([r["hits"][rid]["flagged"] > 0 for r in pos])) if pos else np.nan,
                    "fires_where_absent": float(np.mean([r["hits"][rid]["flagged"] > 0 for r in neg])) if neg else np.nan})
    return out


# ---------------------------------------------------------------- support ticket texts


def support_texts(bank: pathlib.Path) -> dict:
    texts, kinds = [], collections.Counter()
    for t in sorted(bank.glob("*_support_*")):
        q = (t / "question.md").read_text()
        li = read_table(t / "pack", "line_items")
        titles = sorted({s for s in pd.concat([li["title"], li["variant_title"]]).dropna().astype(str) if len(s) > 2},
                        key=len, reverse=True)
        for msg in re.findall(r"Ticket \d+: (.*)", q):
            m = msg
            low = m.lower()
            for s in titles:
                if s.lower() in low:
                    m = re.sub(re.escape(s), "ITEM", m, flags=re.I)
                    low = m.lower()
            m = re.sub(r"C\d{7}", "CUST", m)
            m = re.sub(r"#?\b[A-Z]{0,3}-?\d{3,}\b", "NUM", m)
            m = re.sub(r"(?:CA)?\$\s?[\d,]+\.\d{2}|[\d,]+\.\d{2} ?(?:USD|CAD|dollars)", "AMT", m)
            m = re.sub(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{1,2}(?:st|nd|rd|th)?\b|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b", "DATE", m)
            m = re.sub(r"\s+", " ", m).strip().lower()
            texts.append(m)
    c = collections.Counter(texts)
    return {"tickets": len(texts), "distinct_after_normalising": len(c),
            "top5_share": sum(v for _, v in c.most_common(5)) / max(1, len(texts)),
            "examples_top": [k for k, _ in c.most_common(7)]}


# ---------------------------------------------------------------- reviewer tells


def jaccard_max(sets):
    out = []
    for i, a in enumerate(sets):
        best = 0.0
        for j, b in enumerate(sets):
            if i != j and a and b:
                best = max(best, len(a & b) / len(a | b))
        out.append(best)
    return out


def clusters(sets, thr=0.3):
    parent = list(range(len(sets)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i, j in itertools.combinations(range(len(sets)), 2):
        a, b = sets[i], sets[j]
        if a and b and len(a & b) / len(a | b) >= thr:
            parent[find(i)] = find(j)
    return len({find(i) for i in range(len(sets))})


def reviewer_table(scan) -> pd.DataFrame:
    groups = {"v20": [r for r in scan["synthetic"] if r["group"] == "v20"],
              "v1": [r for r in scan["synthetic"] if r["group"] == "v1"], "real": scan["real"]}
    rows = []

    def add(tell, metric, fn):
        rows.append({"tell": tell, "metric": metric, **{g: fn(rs) for g, rs in groups.items()}})

    q = lambda rs, k, p=50: float(np.nanpercentile([r["features"].get(k, np.nan) for r in rs], p))  # noqa: E731
    # import tag and unscanned labels
    add("'import' tag = unscanned label", "packs with an import tag", lambda rs: sum(r["extra"]["import_tagged"] > 0 for r in rs))
    add("'import' tag = unscanned label", "share of import-tagged orders with a no-scan label",
        lambda rs: (sum(r["extra"]["import_tagged_no_scan"] for r in rs) / max(1, sum(r["extra"]["import_tagged"] for r in rs))) if sum(r["extra"]["import_tagged"] for r in rs) else np.nan)
    add("'import' tag = unscanned label", "share of no-scan orders that carry the import tag",
        lambda rs: sum(r["extra"]["no_scan_and_import_tag"] for r in rs) / max(1, sum(r["extra"]["no_scan_orders"] for r in rs)))
    add("'import' tag = unscanned label", "share of imported orders (truth) with a no-scan label",
        lambda rs: (sum(r["extra"].get("imported_truth_no_scan", 0) for r in rs) / max(1, sum(r["extra"].get("imported_truth", 0) for r in rs))) if rs[0]["group"] != "real" else np.nan)
    add("one exchange app id (580111)", "packs with source 580111", lambda rs: sum("580111" in r["raw"]["sources"] for r in rs))
    add("one exchange app id (580111)", "distinct numeric app-id sources, pooled",
        lambda rs: len({s for r in rs for s in r["raw"]["sources"] if s.isdigit()}))
    add("11 refund-note strings", "distinct refund-note strings, pooled",
        lambda rs: len({n for r in rs for n in r["raw"]["refund_notes"]}))
    add("11 refund-note strings", "noted refunds, pooled", lambda rs: sum(len(r["raw"]["refund_notes"]) for r in rs))
    add("11 refund-note strings", "distinct refund notes per 100 noted refunds, pooled",
        lambda rs: 100 * len({n for r in rs for n in r["raw"]["refund_notes"]}) / max(1, sum(len(r["raw"]["refund_notes"]) for r in rs)))
    add("11 refund-note strings", "median share of a pack's refund notes naming a mechanism", lambda rs: q(rs, "refund_note_mech_share"))
    add("customer-note sentences", "distinct order notes per 100 noted orders, pooled",
        lambda rs: 100 * len({n for r in rs for n in (r["raw"]["order_notes"] or [])}) / max(1, sum(len(r["raw"]["order_notes"] or []) for r in rs)))
    add("customer-note sentences", "share of noted orders carrying one of the 12 most common notes, pooled",
        lambda rs: (lambda c: sum(v for _, v in c.most_common(12)) / max(1, sum(c.values())))(collections.Counter(n for r in rs for n in (r["raw"]["order_notes"] or []))))
    add("gateway names that name the mechanism", "packs with a gateway named like a replacement",
        lambda rs: sum(r["features"].get("gw_named_mechanism", 0) == 1 for r in rs))
    add("gapless order numbers", "packs with no gap in order numbers", lambda rs: sum(r["features"].get("num_gap_share", 1) == 0 for r in rs))
    add("gapless order numbers", "median share of consecutive order numbers with a gap", lambda rs: q(rs, "num_gap_share"))
    add("only USD and US stores", "packs whose shop currency is not USD", lambda rs: sum(r["raw"]["currency"] != "USD" for r in rs))
    add("only USD and US stores", "packs with any order shipped abroad", lambda rs: sum(r["features"].get("geo_abroad_share", 0) > 0 for r in rs))
    add("only USD and US stores", "median share of orders shipped abroad", lambda rs: q(rs, "geo_abroad_share"))
    add("only USD and US stores", "median share of orders shown in another currency", lambda rs: q(rs, "cur_presentment_foreign_share"))
    add("7 reused catalogues", "catalogue clusters (title-set Jaccard >= 0.3) / packs",
        lambda rs: f"{clusters([set(r['raw']['titles']) for r in rs])} / {len(rs)}")
    add("7 reused catalogues", "median of each pack's highest title overlap with another pack (Jaccard)",
        lambda rs: float(np.median(jaccard_max([set(r["raw"]["titles"]) for r in rs]))))
    add("30 states", "distinct shipping regions over all packs", lambda rs: len({s for r in rs for s in r["raw"]["states"]}))
    add("30 states", "median distinct shipping regions per pack", lambda rs: q(rs, "geo_provinces_distinct"))
    add("identical export timestamps", "largest group of packs whose last order has the same timestamp",
        lambda rs: max(collections.Counter(r["raw"]["last_created"] for r in rs).values()))
    add("identical export timestamps", "packs whose last order is stamped on a whole minute (:00 s)",
        lambda rs: sum(r["features"].get("ts_last_order_sec0", 0) == 1 for r in rs))
    return pd.DataFrame(rows)


def main():
    scan = pickle.load(open(CACHE / "scan.pkl", "rb"))
    v20 = [r for r in scan["synthetic"] if r["group"] == "v20"]
    v1 = [r for r in scan["synthetic"] if r["group"] == "v1"]
    tm = pd.read_csv(QB / "analysis" / "mechanisms" / "task_mechanisms.csv")
    cat_tasks = {t: set(g["task"]) for t, g in tm.groupby("type_id")}
    cat_tasks["_all"] = set(tm["task"])
    rows = []
    for rid, (fn, unit, tkey, vocab, claim) in RULES.items():
        a, b = pr(v20, rid), pr(v1, rid)
        row = {"rule": rid, "vocabulary": vocab, "unit": unit, "truth": tkey, "claim": claim}
        row.update({f"v20_{k}": v for k, v in a.items()})
        row.update({f"v1_{k}": v for k, v in b.items()})
        row.update(real_rule(scan["real"], rid, cat_tasks))
        rows.append(row)
    df = pd.DataFrame(rows)
    df.to_csv(RESULTS / "part1_rules.csv", index=False)
    rev = reviewer_table(scan)
    st = {"v20": support_texts(V20_BANK), "v1": support_texts(V1_BANK)}
    rev = pd.concat([rev, pd.DataFrame([
        {"tell": "7 support texts", "metric": "distinct ticket texts after replacing ids, items, dates and amounts",
         "v20": st["v20"]["distinct_after_normalising"], "v1": st["v1"]["distinct_after_normalising"], "real": "n/a"},
        {"tell": "7 support texts", "metric": "tickets", "v20": st["v20"]["tickets"], "v1": st["v1"]["tickets"], "real": "n/a"},
        {"tell": "7 support texts", "metric": "share of tickets in the 5 commonest texts",
         "v20": st["v20"]["top5_share"], "v1": st["v1"]["top5_share"], "real": "n/a"}])], ignore_index=True)
    rev.to_csv(RESULTS / "part1_reviewer_tells.csv", index=False)
    (RESULTS / "part1_support_texts.json").write_text(json.dumps(st, indent=1))
    pd.set_option("display.width", 250)
    pd.set_option("display.max_colwidth", 70)
    print(rev.to_string())
    print(df[["rule", "v20_precision", "v20_recall", "v1_precision", "v1_recall", "real_packs_firing", "real_median_per_1k",
              "named_recall", "named_orders", "fires_where_present", "fires_where_absent"]].round(3).to_string())


if __name__ == "__main__":
    main()

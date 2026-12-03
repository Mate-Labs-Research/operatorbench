"""Scan every pack once: surface-rule hits (with simulator truth for synthetic packs), pack features and the raw
material for the reviewer-tell table. Results go to the scratchpad cache; part1_rule_tells.py and
part3_classifier.py read them.

    venv/bin/python analysis/tell_audit/scan_packs.py
"""

from __future__ import annotations

import json
import multiprocessing as mp
import pathlib
import pickle
import re
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import BUILD, BUILD1_CACHE, CACHE, REAL_BANK, V1_BANK, V20_BANK, load_pack, real_packs, seed_of, text, utc, v1_worlds, v20_worlds  # noqa: E402
from derivations import named_orders  # noqa: E402
from features import WINDOW, features, window_orders  # noqa: E402
from rules import RULES  # noqa: E402


def _to_orders(p: dict, unit: str, ids: set) -> set:
    if unit == "order":
        return set(ids)
    table, col = {"refund": ("refunds", "refund_id"), "line": ("line_items", "line_id"),
                  "fulfillment": ("fulfillments", "fulfillment_id")}[unit]
    df = p.get(table)
    if df is None:
        return set()
    return set(df.loc[df[col].astype(str).isin(ids), "order_id"].astype(str))


def _raw_sets(p: dict) -> dict:
    """Strings the reviewer-tell table pools across packs (window orders only)."""
    o = window_orders(p["orders"])
    ids = set(o["order_id"].astype(str))
    out = {"n_window": len(o), "n_orders": len(p["orders"])}
    out["refund_notes"] = []
    r = p.get("refunds")
    if r is not None and "note" in r:
        rr = r[r["order_id"].astype(str).isin(ids)]
        out["refund_notes"] = [s for s in text(rr["note"]).str.strip() if s]
    out["order_notes"] = [s for s in text(o["note"]).str.strip() if s] if "note" in o else None
    li = p.get("line_items")
    out["titles"] = sorted(set(text(li["title"]).str.lower().str.strip())) if li is not None else []
    out["states"] = sorted(set(o["shipping_province_code"].dropna().astype(str))) if "shipping_province_code" in o else []
    t = p.get("transactions")
    out["gateways"] = sorted(set(text(t["gateway"]))) if t is not None else []
    out["sources"] = sorted(set(o["source_name"].astype(str)))
    out["currency"] = o["currency_code"].astype(str).mode().iloc[0] if len(o) else None
    out["countries"] = sorted(set(o["shipping_country_code"].dropna().astype(str))) if "shipping_country_code" in o else []
    out["last_created"] = str(utc(p["orders"]["created_at"]).max())
    return out


def scan_synthetic(args):
    version, world_dir = args
    world_dir = pathlib.Path(world_dir)
    seed = seed_of(world_dir)
    pack = world_dir / "pack"
    p = load_pack(str(pack))
    truth = json.loads((CACHE / f"truth_{version}_{seed}.json").read_text())
    T = {k: set(v) for k, v in truth["truth"].items()}
    hits = {}
    for rid, (fn, unit, tkey, vocab, _) in RULES.items():
        got = fn(p)
        if got is None:
            hits[rid] = None
            continue
        tru = T.get(tkey, set())
        hits[rid] = {"flagged": len(got), "truth": len(tru), "tp": len(got & tru)}
    # reviewer claim: the import tag and the no-scan label
    from rules import import_tag_gen, import_tag_v20, rc_no_scan
    ns = rc_no_scan(p) or set()
    imp_tag = import_tag_v20(p) | import_tag_gen(p)
    imported = T.get("imported", set())
    extra = {"no_scan_orders": len(ns), "no_scan_and_import_tag": len(ns & imp_tag), "import_tagged": len(imp_tag),
             "import_tagged_no_scan": len(imp_tag & ns), "imported_truth": len(imported),
             "imported_truth_no_scan": len(imported & ns), "imported_truth_tagged": len(imported & imp_tag),
             "never_scanned_truth": len(T.get("never_scanned", set())),
             "never_scanned_and_no_scan": len(T.get("never_scanned", set()) & ns)}
    readme = (pack / "README.md").read_text() if (pack / "README.md").exists() else ""
    return {"group": version, "id": world_dir.name, "hits": hits, "extra": extra, "features": features(p, readme),
            "raw": _raw_sets(p), "info": truth["info"]}


def scan_real(args):
    tid, pack, family = args
    pack = pathlib.Path(pack)
    p = load_pack(str(pack))
    o = p["orders"]
    deriv = (REAL_BANK / tid / "key" / "derivation.md")
    named = named_orders(deriv.read_text(), o) if deriv.exists() else {}
    hits = {}
    for rid, (fn, unit, tkey, vocab, _) in RULES.items():
        got = fn(p)
        if got is None:
            hits[rid] = None
            continue
        as_orders = _to_orders(p, unit, got)
        hits[rid] = {"flagged": len(got), "flagged_orders": len(as_orders),
                     "named_hit": {c: len(as_orders & s) for c, s in named.items() if s},
                     "named_n": {c: len(s) for c, s in named.items() if s}}
    from rules import import_tag_gen, import_tag_v20, rc_no_scan
    ns = rc_no_scan(p) or set()
    imp_tag = import_tag_v20(p) | import_tag_gen(p)
    extra = {"no_scan_orders": len(ns), "no_scan_and_import_tag": len(ns & imp_tag), "import_tagged": len(imp_tag),
             "import_tagged_no_scan": len(imp_tag & ns)}
    readme = (pack / "README.md").read_text() if (pack / "README.md").exists() else ""
    return {"group": "real", "id": tid, "family": family, "hits": hits, "extra": extra,
            "features": features(p, readme), "raw": _raw_sets(p),
            "tables": sorted(k for k in p), "columns": {k: list(v.columns) for k, v in p.items()}}


def main():
    ctx = mp.get_context("spawn")
    if BUILD != "1":  # only the V1 packs changed: reuse build 1's V2.0 and real scans
        old = pickle.load(open(BUILD1_CACHE / "scan.pkl", "rb"))
        jobs = [("v1", str(w)) for w in v1_worlds()]
        with ctx.Pool(12) as pool:
            syn = pool.map(scan_synthetic, jobs)
        for r, (v, w) in zip(syn, jobs):
            pk = pathlib.Path(w) / "pack"
            r["tables"] = sorted(f.stem for f in pk.glob("*.csv"))
            r["columns"] = {f.stem: list(pd.read_csv(f, nrows=0).columns) for f in pk.glob("*.csv")}
        syn = [r for r in old["synthetic"] if r["group"] == "v20"] + syn
        with open(CACHE / "scan.pkl", "wb") as fh:
            pickle.dump({"synthetic": syn, "real": old["real"]}, fh)
        print("scanned", len(jobs), "build-2 V1 packs; reused", len(old["real"]), "real and V2.0 scans")
        return
    jobs = [("v20", str(w)) for w in v20_worlds()] + [("v1", str(w)) for w in v1_worlds()]
    with ctx.Pool(12) as pool:
        syn = pool.map(scan_synthetic, jobs)
        real = pool.map(scan_real, real_packs(), chunksize=1)
    # synthetic column sets, for the schema comparison
    for r, (v, w) in zip(syn, jobs):
        pk = pathlib.Path(w) / "pack"
        r["tables"] = sorted(f.stem for f in pk.glob("*.csv"))
        r["columns"] = {f.stem: list(pd.read_csv(f, nrows=0).columns) for f in pk.glob("*.csv")}
    with open(CACHE / "scan.pkl", "wb") as fh:
        pickle.dump({"synthetic": syn, "real": real}, fh)
    print("scanned", len(syn), "synthetic and", len(real), "real packs")


if __name__ == "__main__":
    main()

"""Rebuild synthetic worlds and extract the simulator's ground truth for every mechanism instance.

    venv/bin/python analysis/tell_audit/worlds.py v20   # V2.0 public worlds w001-w016 (storesim)
    venv/bin/python analysis/tell_audit/worlds.py v1    # V1 dev worlds w1001-w1041 (storesim21)

Each world is rebuilt from its seed in a child process (the two simulators share module names, so a process imports
only one), re-exported to a scratch folder and byte-compared with the published pack, so the truth is known to belong
to the exact records a model sees. Truth is written to CACHE/truth_<version>_<seed>.json as lists of export ids.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import multiprocessing as mp
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import CACHE, QB, RESULTS, V1_BANK, V1_SIM, V20_BANK, V20_SIM, seed_of, v1_worlds, v20_worlds  # noqa: E402

CHECK_FILES = ["orders.csv", "transactions.csv", "refunds.csv", "fulfillments.csv", "line_items.csv"]
PROCESSOR_GATEWAYS = {"shopify_payments", "paypal", "gift_card", "shop_cash", "shopify_store_credit", "bogus",
                      "stripe", "authorize_net", "cash", "shop_pay_installments", "afterpay", "klarna", "affirm",
                      "amazon_payments", "sezzle", "TikTok Shop", "Amazon", "Faire", "Walmart", "eBay"}


def _md5(path: pathlib.Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def _setup(version: str):
    sim = V20_SIM if version == "v20" else V1_SIM
    sys.path.insert(0, str(QB / "harness"))
    sys.path.insert(0, str(sim))


def _world(version: str, seed: int):
    if version == "v20":
        from world import World
        return World(seed)
    import build21
    return build21.world_for(seed)


def extract(args) -> dict:
    version, seed, verify = args
    _setup(version)
    from export import write_pack
    import families as F
    w = _world(version, seed)
    export_at = getattr(w, "export_at", None)
    if export_at is None:
        from world import EXPORT_AT
        export_at = EXPORT_AT
    bank = V20_BANK if version == "v20" else V1_BANK
    pack = bank / "_worlds" / f"w{seed:03d}" / "pack"
    match = None
    if verify:
        tmp = CACHE / f"rebuild_{version}_{seed}"
        if tmp.exists():
            shutil.rmtree(tmp)
        write_pack(w, tmp)
        match = {f: _md5(tmp / f) == _md5(pack / f) for f in CHECK_FILES}
        shutil.rmtree(tmp)

    T = {}

    def add(key, value):
        T.setdefault(key, []).append(value)

    for o in w.orders:
        add(f"kind:{o.kind}", o.id)
        tr = o.truth
        ok_pay = [t for t in o.txns if t.kind in ("SALE", "CAPTURE") and t.status == "SUCCESS"]
        fake = [t for t in ok_pay if not t.real_money and t.gateway != "bogus" and not getattr(t, "after_expiry", False)]
        if fake and not tr.get("unflagged_test"):
            add("typed_free", o.id)  # a typed payment that brought no money in (free replacement)
        if any(getattr(t, "after_expiry", False) and not t.real_money for t in ok_pay):
            add("typed_after_lapse", o.id)  # typed after a lapsed approval: the keys count it as money
        if any(t.real_money and t.gateway not in PROCESSOR_GATEWAYS for t in ok_pay):
            add("typed_genuine", o.id)  # hand-recorded payment that is real money (phone, invoice, wholesale)
        if o.kind == "replacement" and not ok_pay and o.total_price == 0:
            add("zero_replacement", o.id)
        if tr.get("unflagged_test"):
            add("unflagged_test", o.id)
        if o.test:
            add("flagged_test", o.id)
        if o.kind == "imported":
            add("imported", o.id)
        if o.kind != "imported" and (o.created_at - o.processed_at) > dt.timedelta(hours=1):
            add("late_sync", o.id)
        if tr.get("never_scanned"):
            add("never_scanned", o.id)
        if tr.get("relabelled"):
            add("relabelled", o.id)
        if tr.get("resent_on") is not None or (isinstance(o.note, tuple) and "Label never" in str(o.note[0])):
            add("label_resent", o.id)
        if tr.get("false_fulfilled"):
            add("false_fulfilled", o.id)
        if tr.get("post_purchase") is not None:
            add("post_purchase", o.id)
            add("line:post_purchase", tr["post_purchase"].id)
        if tr.get("pp_declined"):
            add("pp_declined", o.id)
        try:
            if F.checkout_uncollected(o):
                add("checkout_uncollected", o.id)
        except Exception:
            pass
        if tr.get("cancel_refund"):
            add("cancel_refund", o.id)
        if tr.get("invoiced"):
            add("invoiced", o.id)
        if tr.get("gift_paid_ship"):
            add("gift_paid_ship", o.id)
        if tr.get("shop_cash"):
            add("shop_cash", o.id)
        if tr.get("oos_refunded"):
            add("oos_refunded", o.id)
        if tr.get("manual_after_expiry"):
            add("manual_after_expiry", o.id)
        if tr.get("checkout_unpaid"):
            add("checkout_unpaid", o.id)
        if o.cancelled_at and o.cancelled_at <= export_at:
            add("cancelled_flag", o.id)
        if tr.get("failed_refunds"):
            add("failed_refund_order", o.id)
            for r in tr["failed_refunds"]:
                add("refund:failed", r.id)
        if any(l.group_id for l in o.lines):
            add("set_order", o.id)
        for l in o.lines:
            if l.group_id:
                add("line:set_piece", l.id)
            if l.added == "edit":
                add("line:edit", l.id)
                add("edit_add", o.id)
        if getattr(o, "exchange_of", None) is not None:
            add("exchange_order", o.id)
        for r in o.refunds:
            add(f"refund:{r.kind}", r.id)
            if r.note:
                add("refund:with_note", r.id)
            if r.kind == "exchange":
                add("swap_order", o.id)
            if r.kind in ("kept", "lost"):
                add("kept_order", o.id)
                if r.note:
                    add("refund:kept_noted", r.id)
            if getattr(r, "logged", None):
                add(f"refund:logged:{r.logged}", r.id)
        for f in o.fulfillments:
            if f.created_at > export_at:
                continue
            if not f.really_shipped:
                add("ful:never_taken", f.id)
                if f.in_transit_at is not None:
                    add("ful:fake", f.id)  # an app marked lines sent in a parcel that left without them
            if not getattr(f, "feed", True):
                add("ful:no_feed", f.id)
                add("no_feed_order", o.id)
    T = {k: sorted(set(v)) for k, v in T.items()}
    cfg = w.cfg
    info = {"version": version, "seed": seed, "orders": len(w.orders), "export_at": export_at.isoformat(),
            "match": match, "vertical": cfg.vertical, "tz": cfg.tz, "country": getattr(cfg, "country", "US"),
            "currency": getattr(cfg, "currency", "USD"), "capture": cfg.capture,
            "migrated_on": str(cfg.migrated_on) if cfg.migrated_on else None,
            "replacement_gateway": cfg.replacement_gateway,
            "returns_app": getattr(cfg, "returns_app", None), "importer_app": getattr(cfg, "importer_app", None),
            "import_tag": getattr(w, "import_tag", None), "exchange_tag": getattr(w, "exchange_tag", None),
            "dead_carrier": getattr(w, "dead_carrier", None),
            "manual_gateways": getattr(cfg, "manual_gateways", ["manual"])}
    out = {"info": info, "truth": T}
    (CACHE / f"truth_{version}_{seed}.json").write_text(json.dumps(out))
    return {k: (len(v) if isinstance(v, list) else v) for k, v in T.items()} | {"_info": info}


def main():
    version = sys.argv[1]
    verify = "--no-verify" not in sys.argv
    worlds = v20_worlds() if version == "v20" else v1_worlds()
    jobs = [(version, seed_of(w), verify) for w in worlds]
    ctx = mp.get_context("spawn")
    with ctx.Pool(min(12, len(jobs))) as pool:
        res = pool.map(extract, jobs)
    bad = [r["_info"]["seed"] for r in res if r["_info"]["match"] and not all(r["_info"]["match"].values())]
    summary = {"version": version, "worlds": len(res), "packs_not_reproduced": bad,
               "worlds_detail": [{"seed": r["_info"]["seed"], "match": r["_info"]["match"],
                                  "counts": {k: v for k, v in r.items() if k != "_info"}} for r in res]}
    (RESULTS / f"truth_summary_{version}.json").write_text(json.dumps(summary, indent=1, default=str))
    print(version, len(res), "worlds; packs not reproduced:", bad)


if __name__ == "__main__":
    main()

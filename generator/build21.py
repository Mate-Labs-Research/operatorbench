"""Build OperatorBench V1's synthetic splits from world seeds.

    python generator/build21.py --split dev --worlds 1001-1041 --out regenerated/dev   # the released dev split
    python generator/build21.py --split dev --worlds 1019 --out regenerated/dev        # one store and its tasks

Each seed makes one store (a "world": world.py) and the tasks the families ask about it (families.py,
families_ledger.py and support.py). A store's records are written to _worlds/wNNNN/pack. The card-processor families
need the processor's payouts, balance transactions and disputes, which the order export does not hold: their tasks get
_worlds/wNNNN/pack_payments, the same order tables (hard links) plus those three. Each task folder holds question.md,
key/answer_key.json, key/meta.json and, on the dev split, SOLUTION.md.

Draws: outside the support queues, about one task in five is a natural draw. Its period is drawn once, so some natural
draws have no mechanism that moves the answer (controls). The other tasks are adversarial draws, drawn again (up to six
draws in all) while a reading that believes every record would still pass. The generator computes that trap-blind
answer itself, by recomputing the family while it believes every record that says something that did not happen. No
question text is parsed. Support queues are drawn once.

The hidden test split uses secret seeds (--secret-seeds, test split only): its tasks and stores get opaque names, and
no seed and no solution note is written anywhere in the output.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import random
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "harness"))

import families as F  # noqa: E402
from catalog import VERTICALS  # noqa: E402
from export import write_pack  # noqa: E402
from grade import grade  # noqa: E402
from world import PACK_MAX_BYTES, World, describe  # noqa: E402

try:  # optional family modules
    import support as S
    SUPPORT = [S.support_a, S.support_b]
except Exception:  # pragma: no cover
    SUPPORT = []
try:
    import families_ledger as FL
    LEDGER_FAMILIES = list(getattr(FL, "FAMILIES", []))
except Exception:  # pragma: no cover
    LEDGER_FAMILIES = []

TRAP_BLIND = [m for m in F.MECHANISMS if m != "store_time"]
VERTICAL_ORDER = sorted(VERTICALS)


def parse_range(text: str):
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def world_for(seed: int) -> World:
    r = random.Random(seed * 31 + 7)
    vertical = VERTICAL_ORDER[seed % len(VERTICAL_ORDER)]
    country = "CA" if r.random() < 0.025 else "US"  # real: 13 of 538 base-rate stores
    export_at = dt.datetime(2026, 11, 30, 6, 0, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=r.randint(0, 62 * 60))
    export_at = export_at.replace(second=0, microsecond=0)
    w = World(seed, export_at=export_at, vertical=vertical, country=country)
    # build 3: the volume cap estimates a pack's size from its line count; a store whose records run longer (long
    # notes, many tags) can pass 40 MB, and is then built again with its volume scaled down to fit
    size = pack_bytes(w)
    if size > PACK_MAX_BYTES:
        w = World(seed, export_at=export_at, vertical=vertical, country=country,
                  volume_scale=0.97 * PACK_MAX_BYTES / size)
    return w


def pack_bytes(w: World) -> int:
    """The unzipped size of the world's pack, as write_pack writes it."""
    import tempfile
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="pack_size_"))
    try:
        write_pack(w, tmp)
        return sum(f.stat().st_size for f in tmp.iterdir())
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def localize(task: dict, w: World) -> dict:
    """Prompts and field docs in the store's own currency."""
    cur = w.cfg.currency
    if cur == "USD":
        return task
    task["prompt"] = task["prompt"].replace(" USD", f" {cur}").replace("$", "C$" if cur == "CAD" else "$")
    for f in task["fields"]:
        f["doc"] = f.get("doc", "").replace(" USD", f" {cur}").replace("$", "C$" if cur == "CAD" else "$")
    return task


def run_family(fam, w, seed_value, ignore=()):
    F.IGNORE.clear()
    F.IGNORE.update(ignore)
    try:
        return fam(w, random.Random(seed_value))
    finally:
        F.IGNORE.clear()


def answer_of(task):
    return {f["name"]: f["truth"] for f in task["fields"]}


def key_of(task):
    key = {"fields": [{k: f[k] for k in ("name", "type", "truth", "also_accept", "tol", "value_type") if k in f} for f in task["fields"]]}
    if task.get("readings"):
        key["readings"] = task["readings"]
    return key


def natural_draw(seed: int, fam_name: str) -> bool:
    h = int(hashlib.sha256(f"{seed}:{fam_name}".encode()).hexdigest()[:8], 16)
    return h % 5 == 0  # about one task in five


def mechanism_notes(w, fam, seed_value, task):
    """Which fields each mechanism moves: the answer recomputed while believing that one mechanism's records."""
    truth = answer_of(task)
    notes = []
    for m in F.MECHANISMS:
        alt = run_family(fam, w, seed_value, ignore=(m,))
        if alt is None:
            continue
        moved = {k: (truth[k], v) for k, v in answer_of(alt).items() if k in truth and v != truth[k]}
        if moved:
            notes.append({"mechanism": m, "moves": moved})
    return notes


def decisive_orders(w, mechanism: str, limit: int = 12):
    flags = {
        "typed_payment": lambda o: any(not t.real_money and t.kind in ("SALE", "CAPTURE") and t.status == "SUCCESS" and t.gateway != "bogus" for t in o.txns),
        "failed_refund": lambda o: bool(o.truth.get("failed_refunds")),
        "swap": lambda o: any(r.kind == "exchange" for r in o.refunds),
        "addon": lambda o: o.truth.get("pp_declined") or F.checkout_uncollected(o),
        "unscanned": lambda o: o.truth.get("never_scanned") or o.truth.get("relabelled"),
        "false_fulfillment": lambda o: bool(o.truth.get("false_fulfilled")),
        "set_pieces": lambda o: any(l.group_id for l in o.lines),
        "imported": lambda o: o.kind == "imported" or o.created_at - o.processed_at > dt.timedelta(hours=1),
        "store_time": lambda o: False,
        "cancel_refund": lambda o: not o.cancelled_at and F.emptied_before_sent(o),
        "test_flag": lambda o: bool(o.truth.get("unflagged_test")),
        "kept_refund": lambda o: any(r.kind in ("kept", "lost") and r.note for r in o.refunds),
        "return_status": lambda o: any(
            F.refund_is_return(o, r) != (F.shows_return(o) or o.fulfillment_status == "UNFULFILLED")
            for r in o.refunds if r.lines and r.kind not in ("exchange", "removal", "retry")),
        "shop_cash": lambda o: any(t.gateway == "shop_cash" and t.kind == "REFUND" for t in o.txns),
        "no_feed": lambda o: any(not f.feed for f in o.fulfillments),
        "paid_status": lambda o: (o.financial_status in F.PAID_STATUSES) != (o.truth.get("money_in", 0) > 0),
        "approval_status": lambda o: o.financial_status == "AUTHORIZED" and any(
            w.export_at - a.created_at >= dt.timedelta(days=7) for a in o.open_auths()),
        "shipping_basis": lambda o: o.shipping_discount > 0,
        "order_count": lambda o: bool(o.customer) and bool(getattr(w, "count_extra", {}).get(o.customer.id)),
    }
    test = flags.get(mechanism)
    if not test:
        return []
    return [o.name for o in w.orders if test(o)][:limit]


def all_families():
    """Every family once, in a fixed order (families.py may already list the support families)."""
    out = []
    for fam in list(F.FAMILIES) + LEDGER_FAMILIES + SUPPORT:
        if fam not in out:
            out.append(fam)
    return out


SUPPORT_NOTE = ("A support task: each ticket is answered from what really happened in this store under the policies "
                "stated in the question (parcels a carrier really took, refunds whose money or credit really reached the "
                "customer, lines that really shipped, charges that really went through, each parcel's delivery day). "
                "The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.")


def build_world(seed: int, out: pathlib.Path, split: str, label: int | None = None, secret: bool = False) -> list:
    """Build one world's tasks. label names the world in the output (the seed itself unless secret seeds are used)."""
    label = seed if label is None else label
    if secret and split == "dev":
        raise SystemExit("secret seeds are for the test split only: dev writes solution notes")
    w = world_for(seed)
    wdir = out / "_worlds" / f"w{label:03d}"
    if wdir.exists():
        shutil.rmtree(wdir)
    counts = write_pack(w, wdir / "pack")
    if LEDGER_FAMILIES:
        # the card-processor families' pack: the same order tables (hard links) and the processor's own tables
        pay = wdir / "pack_payments"
        pay.mkdir(parents=True)
        for f in sorted((wdir / "pack").iterdir()):
            if f.suffix == ".csv":
                os.link(f, pay / f.name)
        shutil.copyfile(wdir / "pack" / "README.md", pay / "README.md")
        FL.write_tables(w, pay)
    made = []
    for i, fam in enumerate(all_families()):
        name = getattr(fam, "__name__", f"f{i}")
        natural = natural_draw(seed, name)
        is_support = fam in SUPPORT  # support answers read the truth directly; the trap-blind switch does not apply
        task = None
        for attempt in range(1 if (natural or is_support) else 6):
            seed_value = seed * 1000 + i + 100 * attempt
            task = run_family(fam, w, seed_value)
            if task is None:
                break
            blind = None if is_support else run_family(fam, w, seed_value, ignore=TRAP_BLIND)
            blind_answer = answer_of(blind) if blind else {}
            # alternative defensible readings (V2.0 rules)
            readings = []
            for mode in ("LENIENT", "LAPSED_ONLY"):
                setattr(F, mode, True)
                try:
                    alt = run_family(fam, w, seed_value)
                finally:
                    setattr(F, mode, False)
                if alt:
                    readings.append(answer_of(alt))
            # a reading that moves one field is a per-field alternative; one that moves several is a joint reading,
            # accepted only as a whole (harness/grade.py), so an answer cannot mix two readings
            task["readings"] = []
            for mode, reading in zip(("LENIENT", "LAPSED_ONLY"), readings):
                moved = {f["name"]: reading[f["name"]] for f in task["fields"]
                         if reading.get(f["name"]) is not None and reading[f["name"]] != f["truth"]}
                # a value the family already accepts for that field on its own (its also_accept) stays acceptable
                # alone: it is left out of the joint reading, so an answer may take it with either reading
                moved = {k: v for k, v in moved.items()
                         if v not in next(x for x in task["fields"] if x["name"] == k).get("also_accept", [])}
                if len(moved) == 1:
                    (name, v), = moved.items()
                    f = next(x for x in task["fields"] if x["name"] == name)
                    if v not in f.get("also_accept", []):
                        f.setdefault("also_accept", []).append(v)
                elif moved and all(r["fields"] != moved for r in task["readings"]):
                    task["readings"].append({"name": mode.lower(), "fields": moved})
            key = key_of(task)
            # Task selection (the adversarial re-roll) keeps the earlier rule, where every alternative value counts per
            # field, so that the joint readings above change only how keys are written, never which tasks are drawn.
            sel_key = {"fields": [dict(f) for f in key["fields"]]}
            for r in task["readings"]:
                for f in sel_key["fields"]:
                    if f["name"] in r["fields"] and r["fields"][f["name"]] not in f.get("also_accept", []):
                        f.setdefault("also_accept", []).append(r["fields"][f["name"]])
            blind_passes = None if is_support else (bool(blind_answer) and grade(sel_key, blind_answer)["passed"])
            if natural or not blind_passes:
                break
        if task is None:
            continue
        task = localize(task, w)
        tid = f"{'d' if split == 'dev' else 't'}{label:03d}_{task['family']}"
        qdir = out / tid
        if qdir.exists():
            shutil.rmtree(qdir)
        (qdir / "key").mkdir(parents=True)
        os.symlink(os.path.relpath(wdir / ("pack_payments" if fam in LEDGER_FAMILIES else "pack"), qdir), qdir / "pack")
        (qdir / "question.md").write_text(task["prompt"] + "\n")
        (qdir / "key" / "answer_key.json").write_text(json.dumps(key_of(task), indent=1))
        notes = [] if is_support else mechanism_notes(w, fam, seed_value, task)
        meta = {"id": tid, "world": label, "split": split, "family": task["family"], "title": task["title"],
                "tests": task["tests"], "track": F.TRACKS.get(task["family"], getattr(fam, "track", "finance")),
                "store": describe(w), "country": w.cfg.country, "currency": w.cfg.currency, "vertical": w.cfg.vertical,
                "export_at": w.export_at.isoformat(), "orders": counts["orders"],
                "draw": "natural" if (natural or is_support) else "adversarial", "trap_blind_answer": blind_answer,
                "trap_blind_passes": blind_passes, "control": bool(blind_passes),
                "mechanisms_moving_answer": [n["mechanism"] for n in notes]}
        (qdir / "key" / "meta.json").write_text(json.dumps(meta, indent=1, default=str))
        if split == "dev" and not secret:
            lines = [f"# Solution note: {tid}", "", f"Family: {task['family']} ({meta['track']}). Draw: {meta['draw']}.", ""]
            lines += ["## Answer", ""] + [f"- `{f['name']}`: {f['truth']}" + (f" (also accepted: {f['also_accept']})" if f.get('also_accept') else "") for f in task["fields"]]
            for r in task.get("readings") or []:
                lines += ["", f"Also accepted, as a whole (second defensible reading '{r['name']}'): " +
                          ", ".join(f"`{k}` = {v}" for k, v in r["fields"].items())]
            lines += ["", "## What moves the answer", ""]
            if is_support:
                lines.append(SUPPORT_NOTE)
            elif not notes:
                lines.append("No record mechanism moves any field in this task: the records can be taken at face value (a control task).")
            for n in notes:
                lines.append(f"- **{n['mechanism']}** moves " + ", ".join(f"`{k}` from {a} (true) to {b} (if believed)" for k, (a, b) in n["moves"].items()))
                orders = decisive_orders(w, n["mechanism"])
                if orders:
                    lines.append(f"  Orders in this store that carry it (first {len(orders)}): {', '.join(orders)}")
            lines += ["", "The answer key is computed by the generator from what really happened in this store "
                      "(storesim21/families.py and families_ledger.py); the trap-blind answer believes every record."]
            (qdir / "SOLUTION.md").write_text("\n".join(lines) + "\n")
        made.append(tid)
    return made


def read_secret_seeds(path: str) -> list:
    """One 64-bit integer seed per line (blank lines ignored)."""
    seeds = []
    for n, line in enumerate(pathlib.Path(path).read_text().splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            seed = int(line)
        except ValueError:
            raise SystemExit(f"{path}: line {n} is not an integer seed")
        if not 0 <= seed < 2 ** 64:
            raise SystemExit(f"{path}: line {n} is not a 64-bit seed")
        seeds.append(seed)
    if len(set(seeds)) != len(seeds):
        raise SystemExit(f"{path}: repeated seed")
    return seeds


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--split", choices=["dev", "test"], required=True)
    p.add_argument("--worlds", help="seeds, e.g. 101-124 or 3,5,7")
    p.add_argument("--secret-seeds", help="test split: a private file of 64-bit seeds, one per line; the output "
                                          "names worlds by line index and never contains a seed")
    p.add_argument("--out", required=True)
    p.add_argument("--skip", type=int, default=0, help="--secret-seeds: leave out the file's first N seeds")
    p.add_argument("--limit", type=int, default=0, help="--secret-seeds: use at most N seeds (after --skip)")
    a = p.parse_args()
    if bool(a.worlds) == bool(a.secret_seeds):
        p.error("give exactly one of --worlds and --secret-seeds")
    if a.secret_seeds and a.split != "test":
        p.error("--secret-seeds is for the test split only (dev writes solution notes)")
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    total = []
    if a.secret_seeds:
        seeds = read_secret_seeds(a.secret_seeds)
        stop = a.skip + a.limit if a.limit else len(seeds)
        for index, seed in enumerate(seeds, 1):
            if index <= a.skip or index > stop:
                continue
            made = build_world(seed, out, a.split, label=index, secret=True)
            total += made
            print(f"world {index:03d}: {len(made)} tasks", flush=True)
    else:
        for seed in parse_range(a.worlds):
            made = build_world(seed, out, a.split)
            total += made
            print(f"world {seed}: {len(made)} tasks", flush=True)
    print(f"{len(total)} tasks in {out}")


if __name__ == "__main__":
    main()

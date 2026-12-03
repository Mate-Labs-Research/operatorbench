"""Part 2c: which tells buy solved tasks? The face-value analyst plus one tell group at a time (V2.0 tasks with the
V2.0 vocabulary, V1 dev tasks with the generic one).

    venv/bin/python analysis/tell_audit/part2_ablation.py
Writes results/part2_ablation.csv.
"""

from __future__ import annotations

import json
import multiprocessing as mp
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import BUILD, BUILD1_RESULTS, RESULTS, V1_BANK, V20_BANK, grade  # noqa: E402
from part2_synthetic import SHARED  # noqa: E402

GROUPS = ["free", "test", "cancel", "refund_notes", "scan", "post_purchase", "set", "resent", "shop_cash"]


def run(args):
    version, bank, prefix = args
    from solver import solve
    vocab = "tells_v20" if version == "v20" else "tells_gen"
    rows = []
    for task in sorted(pathlib.Path(bank).glob(prefix + "_*")):
        fam = task.name.split("_", 1)[1]
        if fam not in SHARED:
            continue
        key = json.loads((task / "key" / "answer_key.json").read_text())
        for g in GROUPS:
            for kind, mode in (("only", f"{vocab}:{g}"), ("all_but", f"{vocab}-{g}")):
                try:
                    ok = grade(key, solve(task, mode))["passed"]
                except Exception:
                    ok = False
                rows.append({"version": version, "task": task.name, "family": fam, "group": g, "kind": kind,
                             "passed": bool(ok)})
    return rows


def main():
    jobs = []
    for bank, version in ((V20_BANK, "v20"), (V1_BANK, "v1")):
        if BUILD != "1" and version == "v20":
            continue
        pre = sorted({p.name.split("_", 1)[0] for p in bank.iterdir() if p.is_dir() and not p.name.startswith("_")})
        jobs += [(version, str(bank), x) for x in pre]
    with mp.get_context("spawn").Pool(10) as pool:
        rows = [r for rs in pool.map(run, jobs, chunksize=1) for r in rs]
    df = pd.DataFrame(rows)
    if BUILD != "1":  # V2.0 unchanged: build 1's rows
        old = pd.read_csv(BUILD1_RESULTS / "part2_ablation.csv")
        df = pd.concat([old[old["version"] == "v20"], df], ignore_index=True)
    df.to_csv(RESULTS / "part2_ablation.csv", index=False)
    syn = pd.read_csv(RESULTS / "part2_synthetic_tasks.csv")
    naive = syn[syn["mode"] == "naive"].set_index("task")["passed"]
    df["naive"] = df["task"].map(naive)
    full = syn[syn["mode"].isin(["tells_v20", "tells_gen"])]
    full = full[((full["version"] == "v20") & (full["mode"] == "tells_v20")) | ((full["version"] == "v1") & (full["mode"] == "tells_gen"))]
    df["full"] = df["task"].map(full.set_index("task")["passed"])
    out = df.groupby(["version", "kind", "group"]).agg(
        solved=("passed", "sum"), tasks=("passed", "size"),
        gained_over_naive=("passed", lambda s: int((s & ~df.loc[s.index, "naive"]).sum())),
        lost_vs_all_tells=("passed", lambda s: int((~s & df.loc[s.index, "full"]).sum())))
    out.to_csv(RESULTS / "part2_ablation_summary.csv")
    print(out)


if __name__ == "__main__":
    main()

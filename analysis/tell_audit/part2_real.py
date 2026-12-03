"""Part 2b: score the tell solver on the real routine tasks whose family matches a synthetic one (R1-R4), and on two
related families (R5, R6). Aggregates only: results/part2_real_summary.csv holds counts per family and mode; per-task
outcomes stay in the scratchpad cache.

    venv/bin/python analysis/tell_audit/part2_real.py
"""

from __future__ import annotations

import json
import multiprocessing as mp
import pathlib
import pickle
import sys
import traceback

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import CACHE, REAL_BANK, RESULTS, grade, real_packs  # noqa: E402


def run_task(args):
    tid, pack, family = args
    from real_solver import REAL_FAMILIES, solve_real
    from solver import MODES
    if family not in REAL_FAMILIES:
        return []
    task = REAL_BANK / tid
    key = json.loads((task / "key" / "answer_key.json").read_text())
    rows, answers = [], {}
    for mode in MODES:
        try:
            ans = solve_real(task, family, mode)
            g = grade(key, ans)
            err = ""
        except Exception as e:
            ans, g = {}, {"passed": False, "right": 0, "of": len(key["fields"])}
            err = type(e).__name__ + ": " + traceback.format_exc(limit=1).splitlines()[-1][:100]
        answers[mode] = json.dumps(ans, sort_keys=True, default=str)
        rows.append({"task": tid, "family": family, "mode": mode, "passed": bool(g["passed"]), "right": g["right"],
                     "of": g["of"], "error": err})
    for r in rows:
        r["changed_vs_naive"] = answers[r["mode"]] != answers["naive"]
    return rows


def main():
    jobs = [j for j in real_packs() if j[2] in ("R1", "R2", "R3", "R4", "R5", "R6")]
    ctx = mp.get_context("spawn")
    with ctx.Pool(12) as pool:
        out = pool.map(run_task, jobs, chunksize=1)
    df = pd.DataFrame([r for rows in out for r in rows])
    with open(CACHE / "part2_real_tasks.pkl", "wb") as fh:  # per-task outcomes: local cache only
        pickle.dump(df, fh)
    summ = df.groupby(["family", "mode"]).agg(tasks=("passed", "size"), solved=("passed", "sum"),
                                               fields_right=("right", "sum"), fields=("of", "sum"),
                                               answers_changed_by_tells=("changed_vs_naive", "sum"),
                                               errors=("error", lambda s: int((s != "").sum()))).reset_index()
    summ.to_csv(RESULTS / "part2_real_summary.csv", index=False)
    print(summ.to_string())
    errs = df[df["error"] != ""]
    if len(errs):
        print(errs.groupby(["family", "mode"])["error"].first())


if __name__ == "__main__":
    main()

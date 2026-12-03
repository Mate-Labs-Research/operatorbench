"""Check that the face-value analyst (solver mode naive) is competent: on V1 dev tasks, compare its answers with the
generator's own trap-blind answer (meta.json trap_blind_answer: the family recomputed believing every record) and with
the key, field by field. Where they differ, the difference should come from the definitional choices the analyst makes
on purpose (processed_at, shipping after discounts, history from orders, refund records as returns).

    venv/bin/python analysis/tell_audit/validate_base.py
Writes results/validate_base_v1.csv.
"""

from __future__ import annotations

import json
import multiprocessing as mp
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import RESULTS, V1_BANK, grade  # noqa: E402

FAMS = ["card_approvals", "monthly_close", "new_vs_returning", "refunds_scorecard", "sale_review", "sales_tax",
        "ship_speed", "welcome_codes"]


def run(prefix):
    from solver import solve
    out = []
    for task in sorted(V1_BANK.glob(prefix + "_*")):
        fam = task.name.split("_", 1)[1]
        if fam not in FAMS:
            continue
        key = json.loads((task / "key" / "answer_key.json").read_text())
        meta = json.loads((task / "key" / "meta.json").read_text())
        tb = meta.get("trap_blind_answer") or {}
        ans = solve(task, "naive")
        tb_key = {"fields": [{**f, "truth": tb.get(f["name"]), "also_accept": []} for f in key["fields"]]}
        g_tb = grade(tb_key, ans)
        g_key = grade(key, ans)
        out.append({"task": task.name, "family": fam, "draw": meta["draw"],
                    "mechanisms": " ".join(meta.get("mechanisms_moving_answer", [])),
                    "fields": g_tb["of"], "fields_equal_trap_blind": g_tb["right"], "all_equal_trap_blind": g_tb["passed"],
                    "fields_equal_key": g_key["right"], "passes_key": g_key["passed"]})
    return out


def main():
    prefixes = sorted({p.name.split("_", 1)[0] for p in V1_BANK.iterdir() if p.is_dir() and not p.name.startswith("_")})
    with mp.get_context("spawn").Pool(12) as pool:
        rows = [r for rs in pool.map(run, prefixes, chunksize=1) for r in rs]
    df = pd.DataFrame(rows)
    df.to_csv(RESULTS / "validate_base_v1.csv", index=False)
    print(df.groupby("family")[["fields", "fields_equal_trap_blind", "all_equal_trap_blind", "fields_equal_key", "passes_key"]].sum())
    print("all:", df[["fields", "fields_equal_trap_blind", "all_equal_trap_blind"]].sum().to_dict(), len(df))


if __name__ == "__main__":
    main()

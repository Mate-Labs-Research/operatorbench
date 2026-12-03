"""Part 2a: score the tell solver on the V2.0 public tasks and the V1 dev tasks (families in both versions).

    venv/bin/python analysis/tell_audit/part2_synthetic.py
Writes results/part2_synthetic_tasks.csv (one row per task and mode; synthetic tasks only).
"""

from __future__ import annotations

import json
import multiprocessing as mp
import pathlib
import signal
import sys
import time
import traceback

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import BUILD, BUILD1_RESULTS, CACHE, RESULTS, V1_BANK, V20_BANK, grade  # noqa: E402

TIMEOUT = 240  # seconds per task and mode; a task that runs out is scored as failed and logged
LOG = CACHE / "part2_synthetic.log"


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()

SHARED = ["card_approvals", "monthly_close", "new_vs_returning", "refunds_scorecard", "sale_review", "sales_tax",
          "ship_speed", "support_a", "support_b", "welcome_codes"]


def run_world(args):
    version, bank, prefix = args
    done = CACHE / f"part2_{version}_{prefix}.json"
    if done.exists():
        return json.loads(done.read_text())
    from solver import MODES, solve
    signal.signal(signal.SIGALRM, _alarm)
    rows = []
    for task in sorted(pathlib.Path(bank).glob(prefix + "_*")):
        family = task.name.split("_", 1)[1]
        if family not in SHARED:
            continue
        key = json.loads((task / "key" / "answer_key.json").read_text())
        meta = json.loads((task / "key" / "meta.json").read_text())
        for mode in MODES:
            t0 = time.time()
            signal.alarm(TIMEOUT)
            try:
                ans = solve(task, mode)
                g = grade(key, ans)
                err = ""
            except Timeout:
                g = {"passed": False, "right": 0, "of": len(key["fields"])}
                err = "timeout"
            except Exception as e:  # report, don't hide
                g = {"passed": False, "right": 0, "of": len(key["fields"])}
                err = repr(e)[:200] + " | " + traceback.format_exc(limit=1).splitlines()[-1][:120]
            finally:
                signal.alarm(0)
            with open(LOG, "a") as fh:
                fh.write(f"{task.name} {mode} {time.time() - t0:.1f}s {err[:60]}\n")
            rows.append({"version": version, "task": task.name, "world": prefix, "family": family, "mode": mode,
                         "passed": bool(g["passed"]), "right": g["right"], "of": g["of"], "error": err,
                         "draw": meta.get("draw", "adversarial"), "control": meta.get("control"),
                         "mechanisms": " ".join(meta.get("mechanisms_moving_answer", []) or [])})
    done.write_text(json.dumps(rows))
    return rows


def main():
    jobs = []
    for bank, version in ((V20_BANK, "v20"), (V1_BANK, "v1")):
        if BUILD != "1" and version == "v20":  # unchanged: build 1's V2.0 rows are reused below
            continue
        prefixes = sorted({p.name.split("_", 1)[0] for p in bank.iterdir() if p.is_dir() and not p.name.startswith("_")})
        jobs += [(version, str(bank), pre) for pre in prefixes]
    ctx = mp.get_context("spawn")
    with ctx.Pool(12) as pool:
        out = pool.map(run_world, jobs, chunksize=1)
    df = pd.DataFrame([r for rows in out for r in rows])
    if BUILD != "1":
        old = pd.read_csv(BUILD1_RESULTS / "part2_synthetic_tasks.csv", keep_default_na=False)
        df = pd.concat([old[old["version"] == "v20"], df], ignore_index=True)
    df.to_csv(RESULTS / "part2_synthetic_tasks.csv", index=False)
    print(df.groupby(["version", "mode"]).agg(tasks=("passed", "size"), solved=("passed", "sum"),
                                                fields=("right", "sum"), of=("of", "sum")))
    errs = df[df["error"] != ""]
    if len(errs):
        print("errors:", len(errs))
        print(errs.groupby(["version", "family", "mode"]).size().head(20))
        print(errs["error"].value_counts().head(10))


if __name__ == "__main__":
    main()

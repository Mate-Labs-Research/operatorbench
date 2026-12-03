"""Run a model over many tasks and trials, a few at a time.

    python harness/batch.py --model gemini-4-carbon --questions d1019_monthly_close d1019_sales_tax --trials 3 --concurrency 6

Finished runs (a result.json without a provider error) are skipped, so the command can be re-run. It uses the same
environment variables as run.py.
"""
import argparse
import concurrent.futures
import json
import pathlib
import subprocess
import sys

KIT = pathlib.Path(__file__).resolve().parents[1]  # the kit's root folder


def done(model, question, trial):
    import os
    run_dir = pathlib.Path(os.environ.get("CB_RUNS_DIR") or KIT / "runs") / model / question / f"trial{trial}"
    result = run_dir / "result.json"
    if not result.exists():
        return False
    stop = json.loads(result.read_text()).get("stop", "")
    return not stop.startswith("provider error")


BANK = None


def one(model, question, trial):
    if done(model, question, trial):
        return f"{model} {question} trial{trial}: already done"
    extra = ["--bank", BANK] if BANK else []
    out = subprocess.run([sys.executable, str(KIT / "harness" / "run.py"), "--model", model, "--questions", question, "--trial", str(trial)] + extra, capture_output=True, text=True)
    return (out.stdout.strip() or out.stderr.strip()[-400:])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--questions", nargs="+", required=True)
    p.add_argument("--trials", type=int, default=3)
    p.add_argument("--concurrency", type=int, default=6)
    p.add_argument("--bank", default=None)
    a = p.parse_args()
    global BANK
    BANK = a.bank
    jobs = [(a.model, q, t) for t in range(1, a.trials + 1) for q in a.questions]
    with concurrent.futures.ThreadPoolExecutor(a.concurrency) as pool:
        for line in pool.map(lambda j: one(*j), jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()

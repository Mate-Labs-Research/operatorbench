"""Summaries of the tell-solver runs for TELL_AUDIT.md: solve rates by version and mode, by family, by draw, and by
the mechanisms that move each task's answer.

    venv/bin/python analysis/tell_audit/part2_report.py
Writes results/part2_summary.json and prints markdown tables.
"""

from __future__ import annotations

import json
import math
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import BUILD, RESULTS  # noqa: E402

MODES = ["naive", "scan_only", "tells_v20", "tells_gen"] + ([f"tells_b{BUILD}"] if BUILD != "1" else [])
VOCABS = ("tells_v20", "tells_gen") + ((f"tells_b{BUILD}",) if BUILD != "1" else ())


def wilson(k, n, z=1.96):
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def rate(g):
    k, n = int(g["passed"].sum()), len(g)
    lo, hi = wilson(k, n)
    return {"solved": k, "tasks": n, "rate": k / n if n else math.nan, "lo": lo, "hi": hi,
            "field_acc": g["right"].sum() / g["of"].sum() if g["of"].sum() else math.nan}


def main():
    df = pd.read_csv(RESULTS / "part2_synthetic_tasks.csv")
    v20mech = json.loads((RESULTS / "v20_mechanisms_moving_answer.json").read_text())
    df.loc[df.version == "v20", "mechanisms"] = df.loc[df.version == "v20", "task"].map(lambda t: " ".join(v20mech.get(t, [])))
    df["mechanisms"] = df["mechanisms"].fillna("")
    out = {"overall": {}, "by_family": {}, "by_draw": {}, "by_mechanism": {}, "best_tell": {}}
    for (v, m), g in df.groupby(["version", "mode"]):
        out["overall"][f"{v}|{m}"] = rate(g)
    # the best a tell vocabulary does per version (one vocabulary for the whole version)
    for v, g in df.groupby("version"):
        best = max((m for m in VOCABS if (g["mode"] == m).any()), key=lambda m: g[g["mode"] == m]["passed"].sum())
        out["best_tell"][v] = {"mode": best, **rate(g[g["mode"] == best])}
        # either vocabulary solves it (an upper bound for a model that tries both)
        piv = g[g["mode"].isin(list(VOCABS))].groupby("task")["passed"].max()
        out["best_tell"][v]["either_vocabulary_solved"] = int(piv.sum())
    for (v, fam, m), g in df.groupby(["version", "family", "mode"]):
        out["by_family"][f"{v}|{fam}|{m}"] = rate(g)
    for (v, d, m), g in df.groupby(["version", "draw", "mode"]):
        out["by_draw"][f"{v}|{d}|{m}"] = rate(g)
    rows = []
    for v, g in df.groupby("version"):
        mechs = sorted({x for s in g["mechanisms"] for x in str(s).split() if x})
        for mech in mechs:
            sub = g[g["mechanisms"].str.split().map(lambda xs: mech in xs)]
            for m in MODES:
                if not (sub["mode"] == m).any():
                    continue
                r = rate(sub[sub["mode"] == m])
                out["by_mechanism"][f"{v}|{mech}|{m}"] = r
    (RESULTS / "part2_summary.json").write_text(json.dumps(out, indent=1))
    # print tables
    def cell(table, key):
        r = out[table].get(key)
        return f"{r['solved']}/{r['tasks']}" if r else "-"
    print("| version | " + " | ".join(MODES) + " |")
    for v in ("v20", "v1"):
        cells = []
        for m in MODES:
            r = out["overall"].get(f"{v}|{m}")
            cells.append(f"{r['solved']}/{r['tasks']} ({100 * r['rate']:.0f}%, fields {100 * r['field_acc']:.0f}%)" if r else "-")
        print(f"| {v} | " + " | ".join(cells) + " |")
    print(out["best_tell"])
    for v in ("v20", "v1"):
        print(f"\n{v} by family (solved/tasks)")
        fams = sorted({k.split('|')[1] for k in out["by_family"] if k.startswith(v + "|")})
        for fam in fams:
            print(f"| {fam} | " + " | ".join(cell("by_family", f"{v}|{fam}|{m}") for m in MODES) + " |")
        print(f"\n{v} by draw")
        for d in sorted({k.split('|')[1] for k in out["by_draw"] if k.startswith(v + "|")}):
            print(f"| {d} | " + " | ".join(cell("by_draw", f"{v}|{d}|{m}") for m in MODES) + " |")
        print(f"\n{v} by mechanism moving the answer (tasks it moves; solved)")
        for mech in sorted({k.split('|')[1] for k in out["by_mechanism"] if k.startswith(v + "|")}):
            print(f"| {mech} | " + " | ".join(cell("by_mechanism", f"{v}|{mech}|{m}") for m in MODES) + " |")
    real = RESULTS / "part2_real_summary.csv"
    if real.exists():
        r = pd.read_csv(real)
        print("\nreal")
        print(r.to_string())


if __name__ == "__main__":
    main()

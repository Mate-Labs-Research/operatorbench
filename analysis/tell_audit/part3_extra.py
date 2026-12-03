"""Part 3b: how deep does the separation go? Forest and logistic AUC for V1 vs real (and V2.0 vs real) after removing
the k strongest single-feature tells (k up to all but 10), and with only individually weak features (single-feature
AUC below 0.75 or below 0.65). Writes results/part3_depth.csv.

    venv/bin/python analysis/tell_audit/part3_extra.py
"""

from __future__ import annotations

import pathlib
import pickle
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import CACHE, RESULTS  # noqa: E402
from part3_classifier import MODELS, cv_auc, frame, usable  # noqa: E402


def main():
    df = frame(pickle.load(open(CACHE / "scan.pkl", "rb")))
    rows = []
    for a in ("v1", "v20"):
        sub = df[df.group.isin([a, "real"])].reset_index(drop=True)
        uni = pd.read_csv(RESULTS / f"part3_univariate_{a}_vs_real.csv")
        cols = usable(sub, [c for c in sub.columns if c != "group"])
        ranked = [f for f in uni["feature"] if f in cols]
        y = (sub.group == a).astype(int).values
        for k in (0, 20, 40, 60, 80, 90, 100, 105, 110):
            keep = [c for c in cols if c not in set(ranked[:k])]
            if len(keep) < 5:
                break
            for name in ("logistic", "forest"):
                r = cv_auc(sub[keep].astype(float), y, MODELS[name], repeats=4)
                rows.append({"comparison": f"{a}_vs_real", "set": f"drop top {k}", "features": len(keep), "model": name,
                             "auc": r["auc_mean"], "lo": r["auc_repeat_lo"], "hi": r["auc_repeat_hi"],
                             "boot_lo": r["auc_boot_lo"], "boot_hi": r["auc_boot_hi"],
                             "strongest_left": uni.loc[uni["feature"].isin(keep), "separation"].max()})
        for thr in (0.75, 0.65, 0.6):
            keep = list(uni.loc[uni["separation"] < thr, "feature"])
            keep = [c for c in keep if c in cols]
            for name in ("logistic", "forest"):
                r = cv_auc(sub[keep].astype(float), y, MODELS[name], repeats=4)
                rows.append({"comparison": f"{a}_vs_real", "set": f"only single-feature AUC < {thr}", "features": len(keep),
                             "model": name, "auc": r["auc_mean"], "lo": r["auc_repeat_lo"], "hi": r["auc_repeat_hi"],
                             "boot_lo": r["auc_boot_lo"], "boot_hi": r["auc_boot_hi"], "strongest_left": thr})
        print(pd.DataFrame([r for r in rows if r["comparison"] == f"{a}_vs_real"]).round(3).to_string())
    pd.DataFrame(rows).to_csv(RESULTS / "part3_depth.csv", index=False)


if __name__ == "__main__":
    main()

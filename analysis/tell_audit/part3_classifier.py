"""Part 3: can a cheap classifier tell synthetic packs from real ones?

Reads the pack features from the scan cache (scan_packs.py) and trains cross-validated classifiers for V2.0 vs real
and V1 vs real: L2 logistic regression on standardised features and a random forest, both with in-fold median
imputation and no missingness indicators. Folds are repeated stratified 5-fold (20 repeats). The AUC is reported as
the mean over repeats with the 2.5-97.5 percentile of repeats, and with a 95% stratified bootstrap interval on the
repeat-averaged out-of-fold scores. Features that still separate V1 from real are ranked by single-feature AUC and by
permutation importance, then removed in steps to see how much separation is left.

Writes aggregates only: results/part3_*.csv and results/part3_summary.json.
"""

from __future__ import annotations

import json
import math
import pathlib
import pickle
import sys
import warnings

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import CACHE, RESULTS  # noqa: E402

warnings.filterwarnings("ignore")
LOG = {"vol_orders_per_day", "src_distinct", "gw_distinct", "fulf_carriers_distinct", "geo_countries_distinct",
       "geo_provinces_distinct", "cat_types_distinct", "li_vendor_distinct", "ship_titles_distinct",
       "tax_titles_distinct", "disc_auto_titles_distinct", "txn_error_codes_distinct", "num_gap_mean",
       "cat_products_per_100_orders", "note_len_median", "cno_median", "fulf_display_distinct"}
MODELS = {
    "logistic": make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                              LogisticRegression(C=0.1, max_iter=5000)),
    "forest": make_pipeline(SimpleImputer(strategy="median"),
                            RandomForestClassifier(n_estimators=300, min_samples_leaf=2, random_state=0, n_jobs=4)),
}


# Scope features: they describe where the pack was cut (real packs end at the builders' 30 November cut, synthetic packs
# at the export moment), not the records. Reported in part 1, kept out of the classifier.
SCOPE = {"ts_last_order_gap_hours", "ts_last_order_sec0"}


def frame(scan: dict) -> pd.DataFrame:
    rows = []
    for r in scan["synthetic"] + scan["real"]:
        rows.append({"group": r["group"], **{k: v for k, v in r["features"].items() if k not in SCOPE}})
    df = pd.DataFrame(rows)
    for c in df.columns:
        if c in LOG:
            df[c] = np.log10(1 + df[c].astype(float))
    return df


def usable(df: pd.DataFrame, cols) -> list:
    out = []
    for c in cols:
        x = df[c].astype(float)
        if x.notna().mean() < 0.5 or x.nunique(dropna=True) < 2:
            continue
        out.append(c)
    return out


def cv_auc(X: pd.DataFrame, y: np.ndarray, model, repeats=20, seed=0):
    rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=repeats, random_state=seed)
    n = len(y)
    scores = np.zeros((repeats, n))
    for i, (tr, te) in enumerate(rskf.split(X, y)):
        m = clone(model).fit(X.iloc[tr], y[tr])
        scores[i // 5, te] = m.predict_proba(X.iloc[te])[:, 1]
    per_repeat = np.array([roc_auc_score(y, s) for s in scores])
    mean_score = scores.mean(axis=0)
    rng = np.random.default_rng(seed)
    pos, neg = np.where(y == 1)[0], np.where(y == 0)[0]
    boots = []
    for _ in range(2000):
        idx = np.concatenate([rng.choice(pos, len(pos)), rng.choice(neg, len(neg))])
        boots.append(roc_auc_score(y[idx], mean_score[idx]))
    return {"auc_mean": float(per_repeat.mean()), "auc_repeat_lo": float(np.percentile(per_repeat, 2.5)),
            "auc_repeat_hi": float(np.percentile(per_repeat, 97.5)), "auc_avg_score": float(roc_auc_score(y, mean_score)),
            "auc_boot_lo": float(np.percentile(boots, 2.5)), "auc_boot_hi": float(np.percentile(boots, 97.5))}


def univariate(df, cols, a, b="real"):
    rows = []
    A, B = df[df.group == a], df[df.group == b]
    for c in cols:
        x = pd.concat([A[c], B[c]]).astype(float)
        y = np.r_[np.ones(len(A)), np.zeros(len(B))]
        ok = x.notna().values
        if ok.sum() < 10 or len(set(y[ok])) < 2:
            continue
        auc = roc_auc_score(y[ok], x.values[ok])
        rows.append({"feature": c, "auc": auc, "separation": abs(auc - 0.5) + 0.5,
                     "synthetic_higher": auc > 0.5,
                     f"{a}_median": float(A[c].median()), f"{a}_p10": float(A[c].quantile(.1)), f"{a}_p90": float(A[c].quantile(.9)),
                     "real_median": float(B[c].median()), "real_p10": float(B[c].quantile(.1)), "real_p90": float(B[c].quantile(.9)),
                     f"{a}_n": int(A[c].notna().sum()), "real_n": int(B[c].notna().sum())})
    return pd.DataFrame(rows).sort_values("separation", ascending=False)


def perm_importance(X, y, model, repeats=2, seed=0):
    rskf = RepeatedStratifiedKFold(n_splits=5, n_repeats=repeats, random_state=seed)
    imp = np.zeros(X.shape[1])
    k = 0
    for tr, te in rskf.split(X, y):
        m = clone(model).fit(X.iloc[tr], y[tr])
        r = permutation_importance(m, X.iloc[te], y[te], scoring="roc_auc", n_repeats=3, random_state=seed)
        imp += r.importances_mean
        k += 1
    return pd.Series(imp / k, index=X.columns).sort_values(ascending=False)


def main():
    scan = pickle.load(open(CACHE / "scan.pkl", "rb"))
    df = frame(scan)
    feats = [c for c in df.columns if c != "group"]
    summary = {"n": df.group.value_counts().to_dict(), "comparisons": {}}
    for a in ("v20", "v1"):
        sub = df[df.group.isin([a, "real"])].reset_index(drop=True)
        cols = usable(sub, feats)
        X = sub[cols].astype(float)
        y = (sub.group == a).astype(int).values
        uni = univariate(sub, cols, a)
        uni.to_csv(RESULTS / f"part3_univariate_{a}_vs_real.csv", index=False)
        res = {"features": len(cols)}
        for name, model in MODELS.items():
            res[name] = cv_auc(X, y, model)
        pi = perm_importance(X, y, MODELS["forest"])
        pi.to_csv(RESULTS / f"part3_permutation_{a}_vs_real.csv", header=["auc_drop"])
        res["top_permutation"] = pi.head(12).round(4).to_dict()
        # how much separation is left once the strongest single-feature tells are removed
        abl = []
        ranked = list(uni["feature"])
        for k in (0, 5, 10, 20, 30, 40):
            keep = [c for c in cols if c not in set(ranked[:k])]
            if len(keep) < 3:
                break
            r = cv_auc(X[keep], y, MODELS["forest"], repeats=4)
            abl.append({"removed_top_k": k, "features_left": len(keep), "forest_auc": r["auc_mean"],
                        "lo": r["auc_repeat_lo"], "hi": r["auc_repeat_hi"]})
        res["ablation"] = abl
        res["features_univariate_auc_ge_0.9"] = int((uni["separation"] >= 0.9).sum())
        res["features_univariate_auc_ge_0.75"] = int((uni["separation"] >= 0.75).sum())
        summary["comparisons"][f"{a}_vs_real"] = res
        print(a, "vs real:", {k: (round(v["auc_mean"], 3), round(v["auc_boot_lo"], 3), round(v["auc_boot_hi"], 3))
                              for k, v in res.items() if isinstance(v, dict) and "auc_mean" in v})
        print("  ablation:", [(x["removed_top_k"], round(x["forest_auc"], 3)) for x in abl])
        print(uni.head(15)[["feature", "separation", "synthetic_higher", f"{a}_median", "real_median"]].to_string())
    # schema: tables and columns synthetic packs carry and real packs never do (format tells, outside the classifier)
    schema = {}
    for grp in ("v20", "v1", "real"):
        packs = [r for r in scan["synthetic"] + scan["real"] if r["group"] == grp]
        cols = {}
        for r in packs:
            for t, cs in r["columns"].items():
                for c in cs:
                    cols[f"{t}.{c}"] = cols.get(f"{t}.{c}", 0) + 1
        schema[grp] = {k: v / len(packs) for k, v in cols.items()}
    only_syn = sorted(k for k in set(schema["v1"]) | set(schema["v20"]) if k not in schema["real"])
    summary["schema_only_in_synthetic"] = only_syn
    summary["schema_only_in_real"] = sorted(k for k in schema["real"] if k not in schema["v1"])
    (RESULTS / "part3_summary.json").write_text(json.dumps(summary, indent=1, default=float))


if __name__ == "__main__":
    main()

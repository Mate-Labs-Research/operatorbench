"""Headline rates and calibration quantiles that moved by more than 10% (relative) between the first run
(../base_rates) and this run. Prints the markdown tables used in CHANGES_FROM_FIRST_RUN.md; reads only aggregate tables.

    venv/bin/python compare_runs.py
"""
import json
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
FIRST = HERE.parent / 'base_rates'
THRESHOLD = 0.10

BR_METRICS = {  # base_rates.csv columns: the summary table of base_rates.md plus the second denominator and the pooled money gap
    'pooled_per_1k': 'pooled /1k', 'alt_rate_per_1k': 'alt. denominator /1k', 'median_store_per_1k': 'store median /1k',
    'p90_store_per_1k': 'store p90 /1k', 'median_store_per_1k_if_any': 'if any: median /1k', 'p90_store_per_1k_if_any': 'if any: p90 /1k',
    'share_stores_any_30d': 'stores ≥1', 'd_share_stores_diff_gt_0.01': 'money: stores > 0.01',
    'd_share_stores_diff_gt_0.5pct': 'money: stores > 0.5%', 'd_pooled_diff_pct_usd_stores': 'money: pooled gap %'}
CT_METRICS = ['p10', 'p25', 'median', 'p75', 'p90', 'pooled']


def fmt(x):
    if pd.isna(x):
        return '—'
    x = float(x)
    return f'{x:,.0f}' if abs(x) >= 1000 else f'{x:.4g}'


def change(a, b):
    if pd.isna(a) or pd.isna(b) or a == b:
        return None
    if a == 0:
        return np.inf
    return (b - a) / abs(a)


def rows(old, new, key, metrics):
    out = []
    for k in old.index:
        for m, label in metrics.items():
            c = change(old.loc[k, m], new.loc[k, m])
            if c is not None and abs(c) > THRESHOLD:
                out.append((k, label, fmt(old.loc[k, m]), fmt(new.loc[k, m]), 'from 0' if np.isinf(c) else f'{c:+.0%}'))
    return out


b0 = pd.read_csv(FIRST / 'base_rates.csv').set_index('mechanism_id')
b1 = pd.read_csv(HERE / 'base_rates.csv').set_index('mechanism_id')
c0 = pd.read_csv(FIRST / 'calibration_tables.csv').set_index('quantity')
c1 = pd.read_csv(HERE / 'calibration_tables.csv').set_index('quantity')
assert list(b0.index) == list(b1.index) and list(c0.index) == list(c1.index), 'row sets differ'

m0, m1 = json.load(open(FIRST / '_meta.json')), json.load(open(HERE / '_meta.json'))
print('| | first run | this run |\n|---|---:|---:|')
for k, v in m0.items():
    print(f'| {k} | {v:,} | {m1[k]:,} |')

br = rows(b0, b1, 'mechanism_id', BR_METRICS)
print(f'\nBase rates: {len(br)} values moved by more than {THRESHOLD:.0%}\n')
print('| # | mechanism | value | first run | this run | change |\n|---|---|---|---:|---:|---:|')
for k, label, a, b, c in br:
    print(f'| {k} | {b0.loc[k, "mechanism"]} | {label} | {a} | {b} | {c} |')

ct = rows(c0, c1, 'quantity', {m: m for m in CT_METRICS})
print(f'\nCalibration: {len(ct)} values moved by more than {THRESHOLD:.0%}\n')
print('| quantity | statistic | first run | this run | change |\n|---|---|---:|---:|---:|')
for k, label, a, b, c in ct:
    print(f'| {k} | {label} | {a} | {b} | {c} |')

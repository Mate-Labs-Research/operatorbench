"""Draw the mechanism 12 sample: 40 stores, seed 20261202, from this run's stores with at least 300 non-test orders created
1-30 Oct 2026 (qA_txn_mechanisms.csv). Same draw as the first run: pandas DataFrame.sample(40, random_state=20261202) on
those stores in merchant-id order (run on the first run's qA output, this code returns its 40 stores exactly).
Writes m12_sample_stores.csv (merchant_id = store key, orders_nontest), in merchant-id order.
Run after qA_txn_mechanisms.sql, before qE_summary_column_sample.sql and vE_summary_column_1store.sql.
"""
import pathlib

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
SEED, N, MIN_ORDERS = 20261202, 40, 300

A = pd.read_csv(HERE / 'qA_txn_mechanisms.csv')
assert list(A.merchant_id) == sorted(A.merchant_id), 'qA rows should be in merchant-id (= store-key) order'
pool = A[A.orders_nontest >= MIN_ORDERS]
sample = pool.sample(N, random_state=SEED)[['merchant_id', 'orders_nontest']].sort_values('merchant_id')
sample.to_csv(HERE / 'm12_sample_stores.csv', index=False)
print(f'pool: {len(pool)} stores with >= {MIN_ORDERS} orders; sample: {len(sample)} stores, {sample.orders_nontest.sum()} orders')

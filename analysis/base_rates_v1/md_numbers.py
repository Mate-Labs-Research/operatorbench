"""Every number quoted in base_rates.md and calibration.md, recomputed from a run's outputs (aggregates only; prints).

    venv/bin/python md_numbers.py                 # this run (base_rates_v1)
    venv/bin/python md_numbers.py ../base_rates   # the first run, to check that the definitions reproduce its pages
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
QB = HERE.parent.parent
D = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
MAJOR = ['USPS', 'UPS', 'FEDEX', 'DHL', 'CANADA POST', 'ONTRAC/LASERSHIP', 'OTHER NATIONAL']

S = pd.read_csv(D / '_per_store_merged.csv')
E = pd.read_csv(D / 'qE_summary_column_sample.csv')
B2 = pd.read_csv(D / 'qB2_unscanned_by_carrier.csv')
Q1 = pd.read_csv(D / 'q01_gateway_inventory.csv', keep_default_na=False)
G = pd.read_csv(D / 'gateway_classes.csv', keep_default_na=False)
Q5 = pd.read_csv(D / 'q05_lag_over_2d_sources.csv', keep_default_na=False, dtype={'source_name': str})
Q6 = pd.read_csv(D / 'q06_typed_and_exchange_sources.csv', keep_default_na=False, dtype={'source_name': str})
BR = pd.read_csv(D / 'base_rates.csv').set_index('mechanism_id')
CT = pd.read_csv(D / 'calibration_tables.csv').set_index('quantity')
meta = json.load(open(D / '_meta.json'))
stores = pd.read_csv(QB / 'stores.csv')
if D == HERE:  # this run: its stores only, keyed like its outputs
    sys.path.insert(0, str(HERE))
    from store_keys import key_map
    K = key_map()
    stores = stores[stores.merchant_id.isin(K)].assign(merchant_id=lambda d: d.merchant_id.map(K))
BIG = S.orders_nontest >= 100
big = S[BIG]
out = {}


def put(k, v):
    out[k] = v


def per_store(num, den, mask=None, scale=1000):
    m = BIG if mask is None else (BIG & mask)
    r = (S.loc[m, num] / S.loc[m, den] * scale).replace([np.inf, -np.inf], np.nan).dropna()
    return r


def q(r, p):
    return float(r.quantile(p)) if len(r) else float('nan')


tot = lambda c: float(S[c].sum())
usd = S.currency == 'USD'

# header
put('stores_in_list', meta['stores_in_list']); put('stores_with_orders', meta['stores_with_orders'])
put('orders', meta['orders']); put('orders_nontest', meta['orders_nontest']); put('stores_100plus', meta['stores_100plus'])
put('stores_paid_base_nonzero', int((S.paid_total_trust.abs() > 0).sum()))
put('stores_refund_base_nonzero', int((S.refund_records_amt.abs() > 0).sum()))
put('usd_stores_in_list', int((stores.currency == 'USD').sum()))

# 1 typed payments
put('m1_typed_orders', tot('m1_typed_orders')); put('m1_typed_per_1k', tot('m1_typed_orders') / tot('orders_nontest') * 1000)
put('m1_typed_stores', int((S.m1_typed_orders > 0).sum()))
put('m1_typed_amt_pct_of_total_usd', S.loc[usd, 'm1_typed_amt'].sum() / S.loc[usd, 'total_all'].sum() * 100)
put('m1_typed_amt_pct_of_paid_usd', S.loc[usd, 'm1_typed_amt'].sum() / S.loc[usd, 'paid_total_trust'].sum() * 100)
put('m1_repl_share_of_typed', tot('m1_typed_repl') / tot('m1_typed_orders') * 100)
for c in ('m1_typed_repl', 'm1_typed_repl_tag', 'm1_typed_repl_note', 'm1_typed_repl_gw', 'm1_term_replac', 'm1_term_foc',
          'm1_term_nc', 'm1_term_rs', 'repl_flag_orders'):
    put(c, tot(c))
put('m1_typed_repl_gw_stores', int((S.m1_typed_repl_gw > 0).sum()))
put('repl_flag_per_1k', tot('repl_flag_orders') / tot('orders_nontest') * 1000)
put('repl_flag_zero_pct', tot('repl_flag_zero_total') / tot('repl_flag_orders') * 100)
put('repl_flag_typed_pct', tot('repl_flag_typed') / tot('repl_flag_orders') * 100)
for src in ('pos', 'web', 'shopify_draft_order', 'shopify-collective-automatic-payments'):
    r = Q6[Q6.source_name == src]
    put(f'q06_typed_{src}', (int(r.typed_orders.iloc[0]), int(r.typed_stores.iloc[0])) if len(r) else None)

# 2 lapsed approvals
for c in ('m2_l1_cancelled', 'm2_l1_typed_after', 'm2_l0_typed_after', 'm2_l1_open_uncollected', 'm2_l1_open_shipped',
          'm2_l1_shows_authorized', 'm2_l1_shows_expired'):
    put(c, tot(c))
put('m2_l0_typed_pct_of_l0', tot('m2_l0_typed_after') / tot('m2_l0') * 100)
put('m2_l0_typed_stores', int((S.m2_l0_typed_after > 0).sum()))
put('m2_l0_typed_top_store_pct', S.m2_l0_typed_after.max() / tot('m2_l0_typed_after') * 100)
put('m2_open_pct_of_l1', tot('m2_l1_open_uncollected') / tot('m2_l1') * 100)
put('m2_capturable_usd', S.loc[usd, 'm2_capturable_diff'].sum()); put('m2_capturable_all', tot('m2_capturable_diff'))
put('m2_capturable_stores', int((S.m2_capturable_diff > 0).sum()))
put('m2_shows_authorized_stores', int((S.m2_l1_shows_authorized > 0).sum()))

# 3 failed refunds
put('m3_fail_txns', tot('m3_fail_txns')); put('m3_orders_later_ok', tot('m3_orders_later_ok'))
put('m3_later_ok_pct', tot('m3_orders_later_ok') / tot('m3_orders') * 100)
put('m3_orders_still_paid', tot('m3_orders_still_paid')); put('m3_orders_cur_total_reduced', tot('m3_orders_cur_total_reduced'))
r = per_store('m3_orders', 'm3_refund_orders', mask=S.orders_with_refund_record >= 100); r = r[r > 0]  # stores with 100+ refunded orders
put('m3_per_1k_refunded_ifany_median', q(r, .5)); put('m3_per_1k_refunded_ifany_p90', q(r, .9))
put('m3_pct_of_refunded_pooled', tot('m3_orders') / tot('m3_refund_orders') * 100)

# 4 exchanges
q6x = Q6[Q6.source_name == '1662707']
put('m4b_top_app_share_pct', float(q6x.exch_nothing_collected.iloc[0]) / tot('m4_exch_nothing_collected') * 100 if len(q6x) else None)
put('m4b_top_app_stores', int(q6x.exch_nc_stores.iloc[0]) if len(q6x) else None)
put('m4c_zero', tot('m4_exch_refunds_zero')); put('m4c_zero_stores', int((S.m4_exch_refunds_zero > 0).sum()))
S = S.assign(exch_ab=S.m4_exch_zero_total + S.m4_exch_nothing_collected)
put('m4ab_pct_of_refunded_pooled', tot('exch_ab') / tot('orders_with_refund_record') * 100)
r = per_store('exch_ab', 'orders_with_refund_record', scale=100); r = r[r > 0]
put('m4ab_pct_ifany_median', q(r, .5)); put('m4ab_pct_ifany_p90', q(r, .9))

# 5 edits and add-ons
put('m5b_pct', tot('m5_grew') / tot('orders_nontest') * 100); put('m5b_edited_pct', tot('m5_edited_grew') / tot('m5_grew') * 100)
put('m5c_pct', tot('m5_late_pay') / tot('orders_nontest') * 100)
for c in ('m5_late_pay_1m_30m', 'm5_late_pay_30m_24h', 'm5_late_pay_24h_plus'):
    put(c, tot(c))
put('m5c_grew_pct', tot('m5_late_pay_grew') / tot('m5_late_pay') * 100)
put('m5d_pct', tot('m5_upsell_like') / tot('orders_nontest') * 100); put('m5d_pct_web', tot('m5_upsell_like') / tot('src_web') * 100)
put('m5d_grew_pct', tot('m5_upsell_like_grew') / tot('m5_upsell_like') * 100)
put('m5d_edited_pct', tot('m5_upsell_like_edited') / tot('m5_upsell_like') * 100)
r = per_store('m5_upsell_like', 'src_web', scale=100); r = r[r > 0]
put('m5d_pct_web_ifany_median', q(r, .5)); put('m5d_pct_web_ifany_p90', q(r, .9))
put('m5_edit_add_pct', (tot('m5_grew') - tot('m5_upsell_like_grew')) / tot('orders_nontest') * 100)
r = per_store('m5_grew', 'orders_nontest', scale=100) - per_store('m5_upsell_like_grew', 'orders_nontest', scale=100)
put('m5_edit_add_median', q(r, .5)); put('m5_edit_add_p90', q(r, .9))
put('m5_shrank_pct', tot('m5_shrank') / tot('orders_nontest') * 100)

# 6 unscanned labels
ok = S.m6e_tracked >= 50
r = per_store('m6e_unscanned', 'm6e_tracked', mask=ok)
put('m6_per_1k_labels_median', q(r, .5)); put('m6_per_1k_labels_p90', q(r, .9))
B2['cov'] = B2.scanned_14d / B2.tracked_14d
bc = B2.groupby('carrier')[['tracked_14d', 'unscanned_noevent_14d']].sum()
for c in ('UPS', 'FEDEX', 'USPS', 'DHL'):
    put(f'm6_carrier_{c}_per_1k', bc.loc[c, 'unscanned_noevent_14d'] / bc.loc[c, 'tracked_14d'] * 1000)
put('m6_then_scanned_pct', tot('m6e_then_scanned') / tot('m6e_unscanned') * 100)
e95 = B2[B2.carrier.isin(MAJOR) & (B2['cov'] >= 0.95)]
put('m6_cov95_per_1k', e95.unscanned_noevent_14d.sum() / e95.tracked_14d.sum() * 1000)
put('m6_no_event_pct_all_tracked', tot('m6_unscanned_noevent_ful') / tot('tracked_14d') * 100)
share = (bc.tracked_14d / bc.tracked_14d.sum() * 100).round(1).sort_values(ascending=False)
put('label_share_by_carrier_pct', share.to_dict())
sc = B2.assign(sh=B2.tracked_14d / B2.groupby('merchant_id').tracked_14d.transform('sum'))
put('carrier_5pct_stores', {c: int(((sc.carrier == c) & (sc.sh >= 0.05)).sum()) for c in ('USPS', 'UPS', 'FEDEX', 'DHL')})

# 7 false fulfilment
put('m7_per_1k_multi', tot('m7_orders_24h') / tot('orders_multi_fulfilled') * 1000)
put('m7_delivered_pct', tot('m7_reused_ful_24h_delivered') / tot('m7_reused_ful_24h') * 100)
put('m7_reused_1h', tot('m7_reused_ful_1h'))

# 8 imported history
l2 = S.lag_over_2d.sort_values(ascending=False)
put('m8_top5_pct', l2.head(5).sum() / l2.sum() * 100)
r = S.loc[S.lag_over_2d > 0, 'm8_lag_days_median']
put('m8_store_median_lag_days', float(r.median())); put('m8_max_lag_days', float(S.m8_lag_days_max.max()))
for src in ('1622947', 'tiktok'):
    rr = Q5[Q5.source_name == src]
    put(f'q05_{src}', (int(rr.orders.iloc[0]), int(rr.stores.iloc[0]), float(rr.median_lag_days.iloc[0])) if len(rr) else None)
put('m8_90d_per_1k', tot('lag_over_2d_90d') / tot('orders_90d') * 1000)
put('m8_90d_store_pct', (S.lag_over_2d_90d > 0).mean() * 100)
put('m8_90d_over30', tot('lag_over_30d_90d')); put('m8_90d_over30_stores', int((S.lag_over_30d_90d > 0).sum()))
put('m8_90d_over30_store_pct', (S.lag_over_30d_90d > 0).mean() * 100)
put('m8_90d_import_tool', tot('lag_over_2d_import_tool_90d'))
put('m8_90d_import_tool_stores', int((S.lag_over_2d_import_tool_90d > 0).sum()))

# 9 price adjustments
put('m9_broad', tot('m9_padj_refunds'))

# 10 late sync
mk = S[S.mkt_orders >= 50]
late = mk.m10_mkt_lag_1h / mk.mkt_orders
put('m10_stores_50mkt', len(mk)); put('m10_none_late_pct', (late == 0).mean() * 100)
put('m10_upto5_late_pct', ((late > 0) & (late <= 0.05)).mean() * 100); put('m10_over_half_pct', (late > 0.5).mean() * 100)
for c in ('m10_mkt_lag_24h', 'm10_mkt_date_differs', 'web_lag_1h', 'app_nonmkt_lag_1h'):
    put(c, tot(c))
put('m10_pct_of_mkt', tot('m10_mkt_lag_1h') / tot('mkt_orders') * 100)

# 11 test orders
put('m11_test_stores', int((S.m11_test > 0).sum())); put('m11_bogus', tot('m11_bogus_not_flagged'))
put('m11_bogus_stores', int((S.m11_bogus_not_flagged > 0).sum()))

# 12 summary column (sample)
long = pd.to_datetime(E.first_order_in_table) < pd.Timestamp('2023-01-01')
put('m12_customers', int(E.customers.sum())); put('m12_orders', int(E.orders.sum()))
put('m12_col_eq_pct', E.col_equals_history.sum() / E.customers.sum() * 100)
put('m12_col_above_pct', E.col_above_history.sum() / E.customers.sum() * 100)
put('m12_col_below_pct', E.col_below_history.sum() / E.customers.sum() * 100)
put('m12_long_stores', int(long.sum()))
put('m12_long_per_1k', E[long].orders_new_disagree.sum() / E[long].orders.sum() * 1000)
put('m12_first_gt1_pct', E.orders_first_col_gt1.sum() / E.orders_new_by_hist.sum() * 100)
put('m12_first_gt1_later_pct_long', E[long].orders_first_col_gt1_later_orders.sum() / E[long].orders_first_col_gt1.sum() * 100)
put('m12_first_gt1_later_pct_all', E.orders_first_col_gt1_later_orders.sum() / E.orders_first_col_gt1.sum() * 100)
put('m12_col1_not_first', int(E.orders_col1_not_first.sum()))
put('m12_2plus_inconsistent_pct', E.customers_2plus_inconsistent.sum() / E.customers_2plus_oct.sum() * 100)
put('m12_stores_start_2026', int((pd.to_datetime(E.first_order_in_table) >= pd.Timestamp('2026-01-01')).sum()))
put('m12_top_store_order_share_pct', E.orders.max() / E.orders.sum() * 100)
put('m12_per_1k_without_top_store', E.drop(E.orders.idxmax()).orders_new_disagree.sum() / E.drop(E.orders.idxmax()).orders.sum() * 1000)

# calibration.md extras
cur = stores.currency.value_counts()
put('currencies', cur.to_dict())
put('home_cc_big', big.home_cc.value_counts().to_dict())
put('non_us_home_stores_50ship', int(((big.home_cc != 'US') & (big.with_ship_country >= 50)).sum()))
put('duplicate_numbers', tot('duplicate_numbers'))
gc = Q1.merge(G[['gateway', 'cls']].drop_duplicates('gateway'), on='gateway', how='left')
rf = gc.groupby('cls').refund_ok.sum()
put('refund_txn_share_by_class_pct', (rf / rf.sum() * 100).round(1).sort_values(ascending=False).to_dict())
typed = G[G.cls.isin(['manual', 'offline_generic', 'custom_other'])][['gateway', 'cls', 'stores', 'paid_web', 'paid_draft', 'paid_pos', 'paid_app_other']]
put('typed_gateways', typed.sort_values('stores', ascending=False).to_dict('records'))
put('cod_money_order_check_seen', sorted(G[G.gateway.str.lower().str.contains(r'cash on delivery|\bcod\b|money order|^check$|cheque', regex=True)].gateway))
st = stores.merge(S[['merchant_id', 'orders_nontest']], on='merchant_id')
st = st[st.orders_nontest >= 100]
gcs = (st.gift_card_pay / st.orders_90d).replace([np.inf, -np.inf], np.nan).dropna()
put('giftcard_pooled_pct', stores.gift_card_pay.sum() / stores.orders_90d.sum() * 100)
put('giftcard_pooled_pct_big', st.gift_card_pay.sum() / st.orders_90d.sum() * 100)
put('giftcard_median_pct', gcs.median() * 100); put('giftcard_p90_pct', gcs.quantile(.9) * 100)
put('pos_store_pct', (big.src_pos > 0).mean() * 100); put('draft_store_pct', (big.src_draft > 0).mean() * 100)
put('mkt_store_pct', (big.src_marketplace > 0).mean() * 100)

for k, v in out.items():
    if isinstance(v, float):
        v = round(v, 4)
    print(f'{k}: {v}')

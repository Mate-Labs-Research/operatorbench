"""Turn the per-store query outputs into base_rates.csv and the numbers quoted in base_rates.md / calibration.md.

Inputs (all in this folder): qA_txn_mechanisms.csv, qB_fulfillment_mechanisms.csv, qB2_unscanned_by_carrier.csv,
qC_dates_sources_calibration.csv, qC90_period_totals.csv, qD_line_items_calibration.csv, qE_summary_column_sample.csv,
qF_gateways_per_store.csv, q01_gateway_inventory.csv, gateway_classes.csv, and ../../stores.csv.
Run: venv/bin/python summarize.py  (writes base_rates.csv, calibration_tables.csv and prints a digest)
"""
import json
import sys
import numpy as np
import pandas as pd

H = '<repo>/analysis/base_rates_v1'
MIN_ORDERS = 100  # per-store distributions use stores with at least this many non-test orders in the window

A = pd.read_csv(f'{H}/qA_txn_mechanisms.csv')
B = pd.read_csv(f'{H}/qB_fulfillment_mechanisms.csv')
B2 = pd.read_csv(f'{H}/qB2_unscanned_by_carrier.csv')
C = pd.read_csv(f'{H}/qC_dates_sources_calibration.csv')
C90 = pd.read_csv(f'{H}/qC90_period_totals.csv')
E = pd.read_csv(f'{H}/qE_summary_column_sample.csv')
stores = pd.read_csv('<repo>/stores.csv')
# this run's stores only (no held-out store), keyed by store key like the query outputs (store_keys.py)
sys.path.insert(0, H)
from store_keys import key_map  # noqa: E402
KEY = key_map()
stores = stores[stores.merchant_id.isin(KEY)].assign(merchant_id=lambda d: d.merchant_id.map(KEY))

S = A.merge(B.drop(columns=['orders', 'orders_nontest']), on='merchant_id', how='left') \
     .merge(C.drop(columns=['orders', 'orders_nontest']), on='merchant_id', how='left') \
     .merge(C90, on='merchant_id', how='left') \
     .merge(stores[['merchant_id', 'currency']], on='merchant_id', how='left')
S = S.fillna({c: 0 for c in S.columns if c not in ('merchant_id', 'currency', 'shop_currency', 'home_cc')})
N_STORES_LIST = len(stores)
N_STORES = len(S)
ORDERS = S.orders_nontest.sum()
BIG = S.orders_nontest >= MIN_ORDERS

# ---- unscanned labels: major carriers, store x carrier groups whose carrier events are recorded (>= 50% scanned)
MAJOR = ['USPS', 'UPS', 'FEDEX', 'DHL', 'CANADA POST', 'ONTRAC/LASERSHIP', 'OTHER NATIONAL']
B2['cov'] = B2.scanned_14d / B2.tracked_14d
elig = B2[B2.carrier.isin(MAJOR) & (B2['cov'] >= 0.5)]
u = elig.groupby('merchant_id')[['tracked_14d', 'unscanned_noevent_14d', 'unscanned_then_scanned_14d', 'unscanned_orders']].sum()
u.columns = ['m6e_tracked', 'm6e_unscanned', 'm6e_then_scanned', 'm6e_unscanned_orders']
S = S.merge(u, on='merchant_id', how='left').fillna({'m6e_tracked': 0, 'm6e_unscanned': 0, 'm6e_then_scanned': 0, 'm6e_unscanned_orders': 0})

rows = []


def per_store_rate(num, den, mask):
    r = (S.loc[mask, num] / S.loc[mask, den] * 1000).replace([np.inf, -np.inf], np.nan).dropna()
    return r


def add(mid, mech, metric, num, den='orders_nontest', alt=None, proxy='', bias='', d=None, store_mask=None, extra=None):
    """num/den are column names in S (den defaults to non-test orders). alt = (column, label) for a second denominator.
    d = (diff_col, base_col, label) for the money check, or None."""
    n = S[num].sum()
    dd = S[den].sum()
    mask = BIG if store_mask is None else (BIG & store_mask)
    r = per_store_rate(num, den, mask)
    row = dict(
        mechanism_id=mid, mechanism=mech, metric=metric, proxy=proxy, likely_bias=bias,
        count_30d=int(round(n)), denominator=den, denominator_30d=int(round(dd)),
        pooled_per_1k=round(n / dd * 1000, 4) if dd else None,
        stores_in_distribution=int(len(r)),
        median_store_per_1k=round(float(r.median()), 4) if len(r) else None,
        p90_store_per_1k=round(float(r.quantile(0.9)), 4) if len(r) else None,
        share_stores_any_30d=round(float((S[num] > 0).mean()), 4),
        share_stores_any_30d_100plus=round(float((S.loc[BIG, num] > 0).mean()), 4),
    )
    rp = r[r > 0]
    row['median_store_per_1k_if_any'] = round(float(rp.median()), 4) if len(rp) else None
    row['p90_store_per_1k_if_any'] = round(float(rp.quantile(0.9)), 4) if len(rp) else None
    if alt:
        acol, alabel = alt
        row['alt_denominator'] = alabel
        row['alt_rate_per_1k'] = round(n / S[acol].sum() * 1000, 4) if S[acol].sum() else None
    if d:
        dcol, bcol, dlabel = d
        diff = S[dcol].abs()
        base = S[bcol].abs()
        has_base = base > 0
        row['d_quantity'] = dlabel
        row['d_share_stores_diff_gt_0.01'] = round(float((diff[has_base] > 0.01).mean()), 4)
        row['d_share_stores_diff_gt_0.5pct'] = round(float((diff[has_base] / base[has_base] > 0.005).mean()), 4)
        usd = (S.currency == 'USD') & has_base
        row['d_pooled_diff_usd_stores'] = round(float(S.loc[usd, dcol].sum()), 2)
        row['d_pooled_diff_pct_usd_stores'] = round(float(S.loc[usd, dcol].sum() / S.loc[usd, bcol].sum() * 100), 4)
        dpos = diff[has_base & (diff > 0.01)] / base[has_base & (diff > 0.01)] * 100
        row['d_median_pct_among_affected'] = round(float(dpos.median()), 4) if len(dpos) else None
    if extra:
        row.update(extra)
    rows.append(row)


# derived columns
S = S.copy()
S['m1_typed_other'] = S.m1_typed_orders - S.m1_typed_repl
S['m1_typed_other_staff'] = S.m1_typed_staff_src - S.m1_typed_repl_staff_src
S['m3_refund_orders'] = S.orders_with_refund_record
S['m8_diff_import'] = S.in_created_not_processed_import_amt - S.in_processed_not_created_import_amt
S['m10_diff_sync'] = S.in_created_not_processed_sync_amt - S.in_processed_not_created_sync_amt
S['m8_diff_all'] = S.oct_total_by_created - S.oct_total_by_processed
S['m9_refund_records'] = S.refund_records

add('1a', 'Typed payment (replacement / reship shorthand)',
    'orders with a successful SALE/CAPTURE > 0 on a manual, offline or merchant-named gateway AND replacement shorthand '
    '(FOC, N/C, RS, no charge, replac*, reship*, resend*, warranty) in the order note, tags or gateway name',
    'm1_typed_repl', proxy='proxy',
    bias='under: shorthand is often only on the original order (not linked) or absent; over: "replace"/"warranty" can be '
         'customer wording or a paid warranty product',
    d=('m1_repl_paid_diff', 'paid_total_trust', 'sum of total_price of orders displayed PAID/PARTIALLY_REFUNDED/REFUNDED vs the '
       'same minus the typed amount on flagged orders'))
add('1a-staff', 'Typed payment (replacement), staff-facing orders only',
    'as 1a, restricted to web / draft / POS orders (excludes app-created orders)', 'm1_typed_repl_staff_src', proxy='proxy',
    bias='as 1a')
add('1b', 'Typed payment (no replacement shorthand)',
    'orders with a typed successful payment and no shorthand: phone, wire, cheque, COD, POS cash, app-created "manual" payments',
    'm1_typed_other', proxy='exact count of typed payments; legitimacy unknown',
    bias='includes many genuine payments (POS cash, wholesale/Collective app orders); some unflagged free replacements')
add('1b-staff', 'Typed payment (no shorthand), staff-facing orders only', 'as 1b, web / draft / POS orders only',
    'm1_typed_other_staff', proxy='exact count', bias='as 1b')
add('1-ref', 'Replacement shorthand on any order', 'orders whose note or tags carry the shorthand (typed or not)',
    'repl_flag_orders', proxy='proxy', bias='keyword proxy; most are $0 orders, not typed payments',
    extra={'note': f"of which total_price = 0: {int(S.repl_flag_zero_total.sum())}; with a typed payment: {int(S.repl_flag_typed.sum())}"})

add('2-L0', 'Lapsed approval (as specified)',
    'orders with a successful processor AUTHORIZATION, created > 7 days before export (1 Dec 2026), with no successful CAPTURE or '
    'VOID against it (parent_transaction_id)', 'm2_l0', proxy='exact on the records',
    bias='over: includes duplicate re-authorisations whose money was captured under another approval')
add('2-L1', 'Lapsed approval, money not collected',
    '2-L0 AND at least half of the largest lapsed approval was never collected by any processor, tender or marketplace payment',
    'm2_l1', proxy='exact on the records',
    d=('m2_paid_diff', 'paid_total_trust', 'sum of total_price of orders displayed paid vs the same minus the uncollected part of '
       'L1 orders that display as paid'))
add('2-typed', 'Lapsed approval later "paid" by a typed payment',
    '2-L0 orders with a typed (manual/offline/custom) successful payment created after the lapsed approval',
    'm2_l0_typed_after', proxy='exact on the records', bias='a later typed payment can be a genuine phone payment',
    alt=('m2_l0', 'per 1,000 lapsed approvals (2-L0)'))
add('2-open', 'Lapsed approval, not cancelled, still uncollected', '2-L1 orders not cancelled and with no later typed payment',
    'm2_l1_open_uncollected', proxy='exact on the records', alt=('m2_l1', 'per 1,000 L1 orders'),
    extra={'note': f"of which fulfilled/partly fulfilled: {int(S.m2_l1_open_shipped.sum())}; still displayed AUTHORIZED: "
                   f"{int(S.m2_l1_shows_authorized.sum())}; displayed EXPIRED: {int(S.m2_l1_shows_expired.sum())}; "
                   f"cancelled L1: {int(S.m2_l1_cancelled.sum())}"})

add('3', 'Failed refund', 'orders with a REFUND transaction with status FAILURE', 'm3_orders', proxy='exact on the records',
    alt=('m3_refund_orders', 'per 1,000 orders with a refund record'),
    extra={'note': f"failed refund transactions: {int(S.m3_fail_txns.sum())}; orders with a later successful refund: "
                   f"{int(S.m3_orders_later_ok.sum())}; orders still displayed PAID: {int(S.m3_orders_still_paid.sum())}"})
add('3-unretried', 'Failed refund never retried',
    'orders with a FAILURE refund and no later SUCCESS refund of at least the same amount', 'm3_unretried_orders',
    proxy='exact on the records', alt=('m3_refund_orders', 'per 1,000 orders with a refund record'),
    d=('m3_unretried_amt_dedup', 'cur_total_all', 'net sales from current_total_price (reduced by the refund record) vs the same '
       'plus the failed, never-retried amount (each distinct failed amount once, capped at the order total)'))

add('4a', 'Exchange: $0 order', 'orders with total_price = 0 and "exchang" in tags, note or source name', 'm4_exch_zero_total',
    proxy='proxy', bias='under: exchange apps that do not tag; over: little (tag is explicit)')
add('4b', 'Exchange order paid only by credits', 'exchange-signal orders with total_price > 0 and nothing collected by any '
    'processor, tender or marketplace payment', 'm4_exch_nothing_collected', proxy='proxy',
    bias='includes exchange orders paid by a typed "manual" credit')
add('4c', 'Exchange noted on a refund', 'refund records whose note mentions "exchang"', 'm4_exch_refunds', proxy='proxy',
    alt=('refund_records', 'per 1,000 refund records'),
    extra={'note': f"refund records with $0 refunded: {int(S.m4_exch_refunds_zero.sum())} (concentrated at {int((S.m4_exch_refunds_zero > 0).sum())} stores)"})

add('5a', 'Edited order', 'orders with edited = true', 'm5_edited', proxy='exact flag')
add('5b', 'Total grew after checkout (line added)', 'orders with total_price > original_total_price + 0.01', 'm5_grew',
    proxy='exact on the records',
    d=('m5_grew_diff', 'total_all', 'sum of total_price vs sum of original_total_price (checkout basket), grown orders only'))
add('5c', 'Payment after checkout (any)', 'orders with a successful SALE or AUTHORIZATION created > 1 min after processed_at',
    'm5_late_pay', proxy='exact on the records', bias='includes app orders that record payment later and re-authorisations',
    extra={'note': f"1-30 min: {int(S.m5_late_pay_1m_30m.sum())}; 30 min-24 h: {int(S.m5_late_pay_30m_24h.sum())}; >24 h: "
                   f"{int(S.m5_late_pay_24h_plus.sum())}; with total grown: {int(S.m5_late_pay_grew.sum())}"})
add('5d', 'Post-purchase add-on signature', 'web orders with a processor/tender payment 1-30 min after processed_at',
    'm5_upsell_like', proxy='proxy',
    extra={'note': f"share with total grown (line added): {S.m5_upsell_like_grew.sum() / S.m5_upsell_like.sum():.3f}; "
                   f"share edited: {S.m5_upsell_like_edited.sum() / S.m5_upsell_like.sum():.3f}"})

carrier_ok = S.m6e_tracked >= 50
add('6', 'Unscanned label', 'tracked SUCCESS fulfillments >= 14 days old with no in_transit_at / delivered_at and a no-event '
    'display status, major carriers, in store x carrier groups where >= 50% of labels have carrier events', 'm6e_unscanned',
    proxy='proxy', bias='over: carrier events missing in the feed; under: stores/carriers with no event feed are excluded',
    alt=('m6e_tracked', 'per 1,000 tracked fulfillments (eligible groups)'), store_mask=carrier_ok,
    extra={'note': f"later scanned fulfillment on the same order: {int(S.m6e_then_scanned.sum())}; all carriers without the "
                   f"coverage filter: {int(S.m6_unscanned_noevent_ful.sum())} of {int(S.tracked_14d.sum())} tracked"})
add('7', 'False fulfillment proxy (tracking reused >= 24 h later)', 'orders where a fulfillment reuses the tracking number of an '
    'earlier fulfillment of the same order created >= 24 h before', 'm7_orders_24h', proxy='proxy',
    bias='under: false fulfillments with new or no tracking; over: real second parcels sent under one label (rare after 24 h)',
    alt=('orders_multi_fulfilled', 'per 1,000 orders with >= 2 fulfillments'),
    extra={'note': f"reuse within 1 h (one parcel split into records): {int(S.m7_reused_ful_1h.sum())} fulfillments; "
                   f"reused >= 24 h and marked delivered: {int(S.m7_reused_ful_24h_delivered.sum())}"})

add('8', 'Imported / back-dated record', 'orders whose created_at is > 2 days after processed_at', 'lag_over_2d',
    proxy='proxy', bias='mixes platform imports with slow channel syncs (TikTok, Faire, wholesale apps); real migrations are bursty',
    d=('m8_diff_import', 'oct_total_by_processed', 'October total of total_price by created_at vs by processed_at, '
       'difference from orders with lag > 2 days'),
    extra={'note': f"90-day rate: {S.lag_over_2d_90d.sum() / S.orders_90d.sum() * 1000:.3f} per 1,000 orders "
                   f"({int((S.lag_over_2d_90d > 0).sum())} stores); lag > 30 days in 90 days: {int(S.lag_over_30d_90d.sum())}; "
                   f"from an import tool source (Matrixify etc.) in 90 days: {int(S.lag_over_2d_import_tool_90d.sum())}"})
add('9', 'Price adjustment', 'refund records whose note says price adjust / match / drop / protect / difference, sale price or '
    'price change, and does not mention return, restock, exchange, damage, colour/size change or cancel', 'm9_strict_refunds',
    proxy='proxy', bias='under: most price adjustments carry no note',
    alt=('refund_records', 'per 1,000 refund records'),
    d=('m9_strict_amt', 'refund_records_amt', 'refund total from refund records (read as returns) vs the same minus price adjustments'),
    extra={'note': f"broad keyword version (price|adjust|match): {int(S.m9_padj_refunds.sum())} refunds; it catches return reasons "
                   f"such as 'does not match description'"})
add('10', 'Late sync (marketplace)', 'marketplace orders (TikTok Shop, Amazon, Walmart, eBay, Target+, Faire, ...) whose '
    'created_at is > 1 h after processed_at', 'm10_mkt_lag_1h', proxy='exact on the records',
    alt=('mkt_orders', 'per 1,000 marketplace orders'),
    d=('m10_diff_sync', 'oct_total_by_processed', 'October total by created_at vs by processed_at, difference from orders with '
       'lag 1 h - 2 days (any channel)'),
    extra={'note': f"lag > 24 h: {int(S.m10_mkt_lag_24h.sum())}; UTC date differs: {int(S.m10_mkt_date_differs.sum())}; "
                   f"non-marketplace app orders with lag > 1 h: {int(S.app_nonmkt_lag_1h.sum())}; web orders with lag > 1 h: "
                   f"{int(S.web_lag_1h.sum())}"})
add('11', 'Test order', 'orders with test = true', 'm11_test', den='orders', proxy='exact flag',
    d=('m11_test_paid_amt', 'paid_total_trust', 'paid total including test orders displayed paid vs excluding them'),
    extra={'note': f"orders paid through the test gateway but not flagged test: {int(S.m11_bogus_not_flagged.sum())}"})

# M12 from the 40-store sample
e = E.copy()
m12 = dict(
    mechanism_id='12', mechanism='Summary column disagrees with history (40-store sample)',
    metric='customer_number_of_orders on the customer\'s latest October order vs that customer\'s orders in the table history; '
           'new-customer flag (column = 1) vs first order in history',
    proxy='proxy (table history may be truncated)', likely_bias='column above history partly reflects history missing from the table',
    count_30d=int(e.orders_new_disagree.sum()), denominator='orders (sample)', denominator_30d=int(e.orders.sum()),
    pooled_per_1k=round(e.orders_new_disagree.sum() / e.orders.sum() * 1000, 4),
    stores_in_distribution=len(e),
    median_store_per_1k=round(float((e.orders_new_disagree / e.orders * 1000).median()), 4),
    p90_store_per_1k=round(float((e.orders_new_disagree / e.orders * 1000).quantile(0.9)), 4),
    share_stores_any_30d=round(float((e.orders_new_disagree > 0).mean()), 4),
    share_stores_any_30d_100plus=round(float((e.orders_new_disagree > 0).mean()), 4),
    alt_denominator='per 1,000 customers: column != history count',
    alt_rate_per_1k=round((e.customers - e.col_equals_history).sum() / e.customers.sum() * 1000, 4),
    note=(f"customers: column = history {e.col_equals_history.sum() / e.customers.sum():.3f}, above {e.col_above_history.sum() / e.customers.sum():.3f}, "
          f"below {e.col_below_history.sum() / e.customers.sum():.3f}; first-in-history orders with column > 1: {int(e.orders_first_col_gt1.sum())} "
          f"(customer has later orders in the table: {int(e.orders_first_col_gt1_later_orders.sum())}; no other order in the table: "
          f"{int(e.orders_first_col_gt1_no_other_orders.sum())}); column = 1 but an earlier order exists: {int(e.orders_col1_not_first.sum())}; "
          f"customers with 2+ October orders whose rows disagree: {int(e.customers_2plus_inconsistent.sum())} of {int(e.customers_2plus_oct.sum())}"),
)
rows.append(m12)

out = pd.DataFrame(rows)
cols = ['mechanism_id', 'mechanism', 'metric', 'proxy', 'likely_bias', 'count_30d', 'denominator', 'denominator_30d', 'pooled_per_1k',
        'alt_denominator', 'alt_rate_per_1k', 'stores_in_distribution', 'median_store_per_1k', 'p90_store_per_1k',
        'share_stores_any_30d', 'share_stores_any_30d_100plus', 'median_store_per_1k_if_any', 'p90_store_per_1k_if_any', 'd_quantity', 'd_share_stores_diff_gt_0.01',
        'd_share_stores_diff_gt_0.5pct', 'd_pooled_diff_usd_stores', 'd_pooled_diff_pct_usd_stores', 'd_median_pct_among_affected', 'note']
out = out.reindex(columns=cols)
out.to_csv(f'{H}/base_rates.csv', index=False)

meta = dict(stores_in_list=N_STORES_LIST, stores_with_orders=N_STORES, stores_100plus=int(BIG.sum()), orders=int(S.orders.sum()),
            orders_nontest=int(ORDERS), m6_stores_eligible=int((carrier_ok & BIG).sum()),
            m12_sample_stores=len(e), m12_sample_orders=int(e.orders.sum()), m12_sample_customers=int(e.customers.sum()))
json.dump(meta, open(f'{H}/_meta.json', 'w'), indent=1)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 40)
print(json.dumps(meta))
print(out[['mechanism_id', 'count_30d', 'pooled_per_1k', 'alt_rate_per_1k', 'stores_in_distribution', 'median_store_per_1k',
           'p90_store_per_1k', 'share_stores_any_30d', 'median_store_per_1k_if_any', 'p90_store_per_1k_if_any', 'd_share_stores_diff_gt_0.01',
           'd_share_stores_diff_gt_0.5pct', 'd_pooled_diff_usd_stores', 'd_pooled_diff_pct_usd_stores', 'd_median_pct_among_affected']].to_string())
for _, r in out.iterrows():
    if isinstance(r.note, str):
        print(r.mechanism_id, '|', r.note)
# storesim21/fit_rates.py joins ../stores.csv on merchant_id for these three 90-day columns. Here merchant_id holds the
# store key, so the columns are carried in this file; the simulator's join then keeps them under the same names.
S = S.merge(stores[['merchant_id', 'cancelled', 'with_code', 'gift_card_pay']], on='merchant_id', how='left')
S.to_csv(f'{H}/_per_store_merged.csv', index=False)

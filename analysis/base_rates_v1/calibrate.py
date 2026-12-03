"""Calibration distributions for the store simulator, from the per-store query outputs (aggregates only).
Run after summarize.py (it reads _per_store_merged.csv). Writes calibration_tables.csv and prints a digest.
"""
import sys

import numpy as np
import pandas as pd

H = '<repo>/analysis/base_rates_v1'
S = pd.read_csv(f'{H}/_per_store_merged.csv')
Dli = pd.read_csv(f'{H}/qD_line_items_calibration.csv')
F = pd.read_csv(f'{H}/qF_gateways_per_store.csv')
G = pd.read_csv(f'{H}/gateway_classes.csv', keep_default_na=False)
E = pd.read_csv(f'{H}/qE_summary_column_sample.csv')
stores = pd.read_csv('<repo>/stores.csv')
sys.path.insert(0, H)
from store_keys import key_map  # noqa: E402
stores = stores[stores.merchant_id.isin(key_map())]  # this run's stores only
BIG = S.orders_nontest >= 100
rows = []


def dist(name, values, unit, note='', pooled=None):
    v = pd.Series(values).dropna()
    rows.append(dict(quantity=name, unit=unit, stores=len(v), pooled=pooled,
                     p10=round(float(v.quantile(0.1)), 4), p25=round(float(v.quantile(0.25)), 4),
                     median=round(float(v.median()), 4), p75=round(float(v.quantile(0.75)), 4),
                     p90=round(float(v.quantile(0.9)), 4), mean=round(float(v.mean()), 4),
                     share_stores_nonzero=round(float((v > 0).mean()), 4), note=note))


big = S[BIG]
# gateways
Fm = F.merge(S[['merchant_id', 'orders_nontest']], on='merchant_id')
Fm = Fm[Fm.orders_nontest >= 100]
for c, label in [('gateways_typed', 'typed (manual + offline + merchant-named)'), ('gateways_manual', 'Shopify "manual"'),
                 ('gateways_offline_generic', 'offline generic (cash, COD, bank deposit, external terminal, ...)'),
                 ('gateways_custom_other', 'other merchant-named'), ('gateways_processor', 'card / wallet / BNPL processors'),
                 ('gateways_all', 'all gateways with a successful payment')]:
    dist(f'distinct gateway names per store: {label}', Fm[c], 'names')
# notes, refunds with notes, tags
dist('share of orders with a note', big.with_note / big.orders_nontest, 'share', pooled=round(S.with_note.sum() / S.orders_nontest.sum(), 4))
dist('share of orders with a note > 20 characters', big.with_note_20 / big.orders_nontest, 'share',
     pooled=round(S.with_note_20.sum() / S.orders_nontest.sum(), 4))
dist('share of orders whose note looks like a support log (cx, Zendesk, Gorgias, ticket, RMA)', big.note_cs_like / big.orders_nontest, 'share',
     pooled=round(S.note_cs_like.sum() / S.orders_nontest.sum(), 4))
rr = big[big.refund_records >= 20]
dist('share of refund records with a note (stores with >= 20 refunds)', rr.refund_records_with_note / rr.refund_records, 'share',
     pooled=round(S.refund_records_with_note.sum() / S.refund_records.sum(), 4))
dist('share of orders with any tag', big.with_tags / big.orders_nontest, 'share', pooled=round(S.with_tags.sum() / S.orders_nontest.sum(), 4))
dist('distinct tags per store (30 days)', big.distinct_tags, 'tags')
# currency
dist('presentment currencies per store (30 days)', big.presentment_currencies, 'currencies')
dist('share of orders in a presentment currency other than the shop currency', big.orders_foreign_presentment / big.orders_nontest, 'share',
     pooled=round(S.orders_foreign_presentment.sum() / S.orders_nontest.sum(), 4))
# geography
gg = big[big.with_ship_country >= 50]
dist('share of shipped orders going outside the home country (home = most common shipping country)',
     gg.ship_outside_home / gg.with_ship_country, 'share', pooled=round(S.ship_outside_home.sum() / S.with_ship_country.sum(), 4))
us = big[(big.home_cc == 'US') & (big.with_ship_country >= 50)]
dist('US states (incl. DC, territories, military) shipped to per US-home store (30 days)', us.us_states, 'states')
nonus = big[(big.home_cc != 'US') & (big.with_ship_country >= 50)]
dist('provinces / regions in the home country per non-US-home store (30 days)', nonus.home_provinces, 'regions')
dist('shipping countries per store (30 days)', big.ship_countries, 'countries')
dist('share of orders with no shipping country', 1 - big.with_ship_country / big.orders_nontest, 'share',
     pooled=round(1 - S.with_ship_country.sum() / S.orders_nontest.sum(), 4))
# order numbers
nn = big[big.numbered_orders >= 100]
dist('share of orders followed by an order-number gap', nn.orders_followed_by_gap / nn.numbered_orders, 'share',
     pooled=round(S.orders_followed_by_gap.sum() / S.numbered_orders.sum(), 4))
dist('missing order numbers per 1,000 orders', nn.missing_numbers / nn.numbered_orders * 1000, 'per 1k',
     pooled=round(S.missing_numbers.sum() / S.numbered_orders.sum() * 1000, 4))
# catalog
L = Dli.merge(S[['merchant_id', 'orders_nontest']], on='merchant_id')
L = L[L.orders_nontest >= 100]
dist('distinct products sold per store (30 days)', L.distinct_products, 'products')
dist('distinct variants sold per store (30 days)', L.distinct_variants, 'variants')
dist('line items per order (store mean)', L.lines_per_order, 'lines')
dist('units per order (store mean)', L.units_per_order, 'units')
dist('share of orders with 2+ lines', L.share_multi_line, 'share')
dist('share of lines on a subscription selling plan', L.lines_with_selling_plan / L.lines, 'share',
     pooled=round(Dli.lines_with_selling_plan.sum() / Dli.lines.sum(), 4))
dist('share of lines whose product is no longer ACTIVE (current state)', L.lines_product_not_active / L.lines, 'share',
     pooled=round(Dli.lines_product_not_active.sum() / Dli.lines.sum(), 4))
# sources
src_cols = {'src_web': 'web (online store)', 'src_subscription': 'subscription contract renewals', 'src_marketplace': 'marketplace',
            'src_app_id': 'other app (numeric app id)', 'src_other_named': 'other named channel', 'src_pos': 'POS',
            'src_draft': 'draft order'}
for c, label in src_cols.items():
    dist(f'source share: {label}', big[c] / big.orders_nontest, 'share', pooled=round(S[c].sum() / S.orders_nontest.sum(), 4))
dist('distinct source names per store (30 days)', big.distinct_sources, 'sources')
# fulfilment and refunds (context for the simulator)
dist('share of orders with 2+ fulfillments', big.orders_multi_fulfilled / big.orders_nontest, 'share',
     pooled=round(S.orders_multi_fulfilled.sum() / S.orders_nontest.sum(), 4))
dist('median hours from order to first fulfillment (per store)', big.ship_lag_h_median, 'hours')
dist('share of orders with a refund record', big.orders_with_refund_record / big.orders_nontest, 'share',
     pooled=round(S.orders_with_refund_record.sum() / S.orders_nontest.sum(), 4))
dist('share of orders with total_price = 0', big.zero_total_orders / big.orders_nontest, 'share',
     pooled=round(S.zero_total_orders.sum() / S.orders_nontest.sum(), 4))
dist('share of orders edited', big.m5_edited / big.orders_nontest, 'share', pooled=round(S.m5_edited.sum() / S.orders_nontest.sum(), 4))
dist('share of orders without a customer (sample of 40 stores)', E.oct_orders_no_customer / E.oct_orders, 'share',
     pooled=round(E.oct_orders_no_customer.sum() / E.oct_orders.sum(), 4))

out = pd.DataFrame(rows)
out.to_csv(f'{H}/calibration_tables.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 70)
print(out.drop(columns=['note']).to_string())

# generic gateway names with store counts (from the inventory: generic, brand-free names only)
print('\nstore currencies:', stores.currency.value_counts().to_dict())
print('home countries (stores >= 100 orders):', big.home_cc.value_counts().head(10).to_dict())
print('typed gateway names by class, stores using them (successful payments):')
t = G[G.cls.isin(['manual', 'offline_generic', 'custom_other'])].sort_values('stores', ascending=False)
print(t[['gateway', 'cls', 'stores', 'paid_txns', 'paid_web', 'paid_draft', 'paid_pos', 'paid_app_other']].to_string(index=False))
print('share of stores (>=100 orders) with >= 1 typed gateway:', round(float((Fm.gateways_typed > 0).mean()), 4),
      '| with a non-"manual" typed name:', round(float(((Fm.gateways_offline_generic + Fm.gateways_custom_other) > 0).mean()), 4))
print('stores with lag > 30 days orders in 90 days:', int((S.lag_over_30d_90d > 0).sum()), 'of', len(S),
      '| stores with POS orders:', int((S.src_pos > 0).sum()), '| draft:', int((S.src_draft > 0).sum()),
      '| marketplace:', int((S.src_marketplace > 0).sum()))

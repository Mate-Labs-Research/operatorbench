# Changes from the first run

## The exclusion

This run leaves out the 130 stores listed in `../base_rates/heldout_merchants.txt`, the stores whose October 2026 records
form the held-out real-store test splits. The first run (`../base_rates`) computed the base rates and calibration tables
over all 668 connected stores, those 130 included, and the public store simulator is calibrated on these tables, so the
hidden tasks' stores leaked into it. Here every query, the gateway classes built from the gateway inventory, and the
mechanism 12 sample see only the other 538 stores. Nothing else in the method changed: same window, export date, query
logic, keyword patterns, gateway-class rules, thresholds and validation stores (none of which is held out).

## Store counts

| | first run | this run |
|---|---:|---:|
| Stores in the list | 668 | 538 |
| Stores with orders in the window | 666 | 536 |
| Stores with 100+ non-test orders (per-store distributions) | 621 | 492 |
| Stores with 300+ non-test orders (mechanism 12 sampling pool) | 581 | 452 |
| Orders created 1–30 Oct 2026 | 9,914,531 | 9,070,016 |
| Non-test orders | 9,911,080 | 9,067,576 |
| Stores using USD | 654 | 525 |
| Stores in the unscanned-label distribution (mechanism 6) | 583 | 458 |
| Mechanism 12 sample: stores | 40 | 40 |
| Mechanism 12 sample: October orders with a customer | 642,029 | 1,614,822 |
| Mechanism 12 sample: customers | 573,756 | 1,330,516 |

Mechanism 12: 10 of the first run's 40 sample stores were held out, so the sample was redrawn with the same seed
(20261202) and the same method from the 452 remaining stores with at least 300 October orders. The new sample shares 3
stores with the old one, and one of its stores holds 70% of the sample's orders, so mechanism 12's pooled figures and the
guest-order row of the calibration table moved mostly because the sample changed.

## Where the changes come from

The first run's per-store rows restricted to this run's 538 stores give exactly this run's `base_rates.csv` for
mechanisms 1–11 and its `calibration_tables.csv` for every row except two: the guest-order share (new mechanism 12
sample) and the per-store median ship lag, whose BigQuery approximate quantiles vary slightly between runs (by less than
1% here). So the moves below are the effect of leaving the held-out stores out (and, for mechanism 12, of the redraw),
not of data that changed between the runs.

## Headline rates that moved by more than 10%

Relative change of each `base_rates.csv` rate (the summary-table columns of `base_rates.md`, the second-denominator rate
and the pooled money gap), first run → this run; 56 values. Counts are not listed: they fall with the store count by
construction. Values marked /1k are per 1,000 of the row's denominator in `base_rates.csv` (non-test orders; all orders
for 11; sample orders for 12) or, for "alt. denominator", of its second denominator; "stores ≥1" and the money shares
are fractions of stores; the pooled money gap is in percent.

Largest moves: tracking reused ≥ 24 h later (7) falls from 0.45 to 0.14 per 1,000 orders (−70%); late marketplace sync
(10) from 21.3 to 17.2 per 1,000 orders and from 195 to 158 per 1,000 marketplace orders (−19%); typed payments without
shorthand (1b) from 7.2 to 5.8 (−20%); test orders (11) from 0.35 to 0.27 (−23%); the summary-column disagreement (12,
new sample) from 71 to 101 per 1,000 orders (+42%).

| # | mechanism | value | first run | this run | change |
|---|---|---|---:|---:|---:|
| 1a | Typed payment (replacement / reship shorthand) | pooled /1k | 0.1996 | 0.1691 | -15% |
| 1a | Typed payment (replacement / reship shorthand) | if any: median /1k | 0.5977 | 0.4762 | -20% |
| 1a | Typed payment (replacement / reship shorthand) | if any: p90 /1k | 4.824 | 3.54 | -27% |
| 1a | Typed payment (replacement / reship shorthand) | money: stores > 0.5% | 0.0091 | 0.0075 | -18% |
| 1a | Typed payment (replacement / reship shorthand) | money: pooled gap % | 0.0204 | 0.0102 | -50% |
| 1a-staff | Typed payment (replacement), staff-facing orders only | pooled /1k | 0.1143 | 0.0923 | -19% |
| 1a-staff | Typed payment (replacement), staff-facing orders only | if any: median /1k | 0.3115 | 0.2512 | -19% |
| 1a-staff | Typed payment (replacement), staff-facing orders only | if any: p90 /1k | 3.126 | 2.661 | -15% |
| 1b | Typed payment (no replacement shorthand) | pooled /1k | 7.183 | 5.767 | -20% |
| 1b | Typed payment (no replacement shorthand) | store p90 /1k | 27.76 | 24.17 | -13% |
| 1b | Typed payment (no replacement shorthand) | if any: median /1k | 2.366 | 2.032 | -14% |
| 1b | Typed payment (no replacement shorthand) | if any: p90 /1k | 54.07 | 44.08 | -18% |
| 1b-staff | Typed payment (no shorthand), staff-facing orders only | store p90 /1k | 5.666 | 6.685 | +18% |
| 1b-staff | Typed payment (no shorthand), staff-facing orders only | if any: median /1k | 0.7886 | 0.8875 | +13% |
| 2-L0 | Lapsed approval (as specified) | store p90 /1k | 0.3249 | 0.272 | -16% |
| 2-L0 | Lapsed approval (as specified) | if any: median /1k | 0.3657 | 0.2897 | -21% |
| 2-L1 | Lapsed approval, money not collected | store p90 /1k | 0.2823 | 0.216 | -23% |
| 2-L1 | Lapsed approval, money not collected | if any: median /1k | 0.3666 | 0.3142 | -14% |
| 2-L1 | Lapsed approval, money not collected | money: pooled gap % | 0.006 | 0.0043 | -28% |
| 2-typed | Lapsed approval later "paid" by a typed payment | if any: median /1k | 0.5314 | 0.8587 | +62% |
| 2-typed | Lapsed approval later "paid" by a typed payment | if any: p90 /1k | 7.353 | 8.598 | +17% |
| 2-open | Lapsed approval, not cancelled, still uncollected | store p90 /1k | 0.153 | 0.1028 | -33% |
| 2-open | Lapsed approval, not cancelled, still uncollected | if any: median /1k | 0.3545 | 0.2823 | -20% |
| 2-open | Lapsed approval, not cancelled, still uncollected | if any: p90 /1k | 3.984 | 2.859 | -28% |
| 3 | Failed refund | store p90 /1k | 0.183 | 0.1464 | -20% |
| 3 | Failed refund | if any: median /1k | 0.183 | 0.1394 | -24% |
| 3 | Failed refund | if any: p90 /1k | 1.432 | 1.106 | -23% |
| 3-unretried | Failed refund never retried | if any: p90 /1k | 0.9191 | 0.7448 | -19% |
| 4b | Exchange order paid only by credits | if any: p90 /1k | 39.66 | 45.09 | +14% |
| 4c | Exchange noted on a refund | if any: median /1k | 0.2408 | 0.1947 | -19% |
| 4c | Exchange noted on a refund | if any: p90 /1k | 4.397 | 2.209 | -50% |
| 5a | Edited order | store p90 /1k | 109.6 | 125.2 | +14% |
| 5a | Edited order | if any: median /1k | 15.84 | 17.54 | +11% |
| 5a | Edited order | if any: p90 /1k | 114.3 | 129.3 | +13% |
| 5c | Payment after checkout (any) | store median /1k | 3.142 | 3.565 | +13% |
| 5c | Payment after checkout (any) | if any: median /1k | 6.375 | 7.676 | +20% |
| 7 | False fulfillment proxy (tracking reused >= 24 h later) | pooled /1k | 0.4484 | 0.1359 | -70% |
| 7 | False fulfillment proxy (tracking reused >= 24 h later) | alt. denominator /1k | 3.645 | 1.166 | -68% |
| 7 | False fulfillment proxy (tracking reused >= 24 h later) | if any: p90 /1k | 5.769 | 4.076 | -29% |
| 8 | Imported / back-dated record | if any: median /1k | 0.8865 | 0.7307 | -18% |
| 8 | Imported / back-dated record | if any: p90 /1k | 20.43 | 30.15 | +48% |
| 8 | Imported / back-dated record | money: stores > 0.01 | 0.0634 | 0.0526 | -17% |
| 8 | Imported / back-dated record | money: stores > 0.5% | 0.0181 | 0.0132 | -27% |
| 8 | Imported / back-dated record | money: pooled gap % | 0.0207 | 0.0271 | +31% |
| 10 | Late sync (marketplace) | pooled /1k | 21.29 | 17.16 | -19% |
| 10 | Late sync (marketplace) | alt. denominator /1k | 194.8 | 158 | -19% |
| 10 | Late sync (marketplace) | if any: p90 /1k | 149.4 | 130.1 | -13% |
| 10 | Late sync (marketplace) | money: stores > 0.5% | 0.0045 | 0.0038 | -16% |
| 11 | Test order | pooled /1k | 0.3481 | 0.269 | -23% |
| 11 | Test order | if any: median /1k | 0.3214 | 0.4073 | +27% |
| 11 | Test order | if any: p90 /1k | 251.6 | 401.1 | +59% |
| 11 | Test order | money: pooled gap % | 0.0225 | 0.0095 | -58% |
| 12 | Summary column disagrees with history (40-store sample) | pooled /1k | 71.15 | 100.9 | +42% |
| 12 | Summary column disagrees with history (40-store sample) | alt. denominator /1k | 101 | 46.7 | -54% |
| 12 | Summary column disagrees with history (40-store sample) | store median /1k | 66.93 | 83 | +24% |
| 12 | Summary column disagrees with history (40-store sample) | store p90 /1k | 178.4 | 259.5 | +45% |

## Calibration quantiles that moved by more than 10%

Relative change of the p10, p25, median, p75 and p90 (and the pooled share) of each `calibration_tables.csv` row, first
run → this run; 39 values. Values are as stored in the table (4 decimals), so a few small shares double on a step of
0.0001. Largest moves: missing order numbers per 1,000 orders, median 0.08 → 0.13 (+65%); POS share of orders, pooled
1.7% → 1.3% (−23%); distinct gateway names per store, median 6 → 5; offline generic gateway names, p90 0 → 1.

| quantity | statistic | first run | this run | change |
|---|---|---:|---:|---:|
| distinct gateway names per store: offline generic (cash, COD, bank deposit, external terminal, ...) | p90 | 0 | 1 | from 0 |
| distinct gateway names per store: all gateways with a successful payment | median | 6 | 5 | -17% |
| share of orders with a note | p10 | 0.0002 | 0.0004 | +100% |
| share of orders with a note | p75 | 0.153 | 0.1698 | +11% |
| share of orders with a note > 20 characters | p25 | 0.005 | 0.0059 | +18% |
| share of orders whose note looks like a support log (cx, Zendesk, Gorgias, ticket, RMA) | pooled | 0.0042 | 0.0035 | -17% |
| distinct tags per store (30 days) | p10 | 9 | 8 | -11% |
| distinct tags per store (30 days) | p90 | 3,744 | 4,365 | +17% |
| presentment currencies per store (30 days) | p75 | 4 | 5 | +25% |
| presentment currencies per store (30 days) | p90 | 12 | 13.9 | +16% |
| share of orders in a presentment currency other than the shop currency | p75 | 0.0116 | 0.0154 | +33% |
| share of shipped orders going outside the home country (home = most common shipping country) | median | 0.0033 | 0.0037 | +12% |
| share of shipped orders going outside the home country (home = most common shipping country) | p75 | 0.0205 | 0.0258 | +26% |
| provinces / regions in the home country per non-US-home store (30 days) | p10 | 3.6 | 3.2 | -11% |
| share of orders with no shipping country | p90 | 0.1024 | 0.1164 | +14% |
| share of orders followed by an order-number gap | p75 | 0.002 | 0.0025 | +25% |
| share of orders followed by an order-number gap | p90 | 0.0122 | 0.0142 | +16% |
| missing order numbers per 1,000 orders | median | 0.0816 | 0.1344 | +65% |
| missing order numbers per 1,000 orders | p75 | 2.282 | 2.85 | +25% |
| missing order numbers per 1,000 orders | p90 | 18.45 | 22.14 | +20% |
| distinct variants sold per store (30 days) | p90 | 3,488 | 3,934 | +13% |
| source share: web (online store) | p10 | 0.107 | 0.0884 | -17% |
| source share: marketplace | median | 0.0012 | 0.0008 | -33% |
| source share: other app (numeric app id) | p10 | 0.0059 | 0.0066 | +12% |
| source share: other named channel | p75 | 0.0038 | 0.0034 | -11% |
| source share: other named channel | p90 | 0.0483 | 0.058 | +20% |
| source share: POS | p90 | 0.017 | 0.015 | -12% |
| source share: POS | pooled | 0.0167 | 0.0128 | -23% |
| source share: draft order | p25 | 0.0019 | 0.0021 | +11% |
| share of orders with 2+ fulfillments | median | 0.0262 | 0.0297 | +13% |
| share of orders with 2+ fulfillments | p75 | 0.2018 | 0.2343 | +16% |
| median hours from order to first fulfillment (per store) | p10 | 8.35 | 6.865 | -18% |
| share of orders with a refund record | median | 0.0408 | 0.0454 | +11% |
| share of orders with total_price = 0 | p10 | 0.001 | 0.0005 | -50% |
| share of orders with total_price = 0 | p25 | 0.0088 | 0.0076 | -14% |
| share of orders edited | p10 | 0.0006 | 0.0005 | -17% |
| share of orders edited | p90 | 0.1096 | 0.1252 | +14% |
| share of orders without a customer (sample of 40 stores) | p75 | 0.0006 | 0 | -100% |
| share of orders without a customer (sample of 40 stores) | p90 | 0.0169 | 0.0056 | -67% |

## Other differences from the first run's folder (no effect on any number)

- **No merchant ids, store names or customer data outside `_stores_in_list.sqlfrag`.** Per-store tables hold a store key
  (`s001`–`s538`, the store's position in the sorted list) in their `merchant_id` column; the saved queries hold
  placeholders that `run_sql.py` fills in when it sends them; validation stores are named by key. Two gateway names that
  contain a store's name are masked (`[store]`): one has no successful payment or approval in the window and the other is
  a store-credit tender, which no query lists by name. Eleven corporate-gifting client accounts used as gateway names are
  masked (`CLIENT01-XXXXXXX` …), and per-order validation listings show `o001`, `o002`, … instead of order names.
- **Simulator switch.** `_per_store_merged.csv` also carries the three 90-day `stores.csv` columns the simulator joins by
  merchant id (`cancelled`, `with_code`, `gift_card_pay`), so `storesim21/fit_rates.py` runs on this folder by changing
  only its base path; its fitted rates equal those from a join on real merchant ids.
- **Gateway classes** come from this run's own inventory: names seen only at held-out stores drop out of the class lists
  (they cannot match this run's stores); no name changed class.
- **Cost:** 33 queries, 77.6 GB billed (`cost_log.csv`), against 107 GB for the first run.

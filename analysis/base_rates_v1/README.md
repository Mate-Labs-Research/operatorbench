# Base rates and calibration targets (Mate CommerceBench), second run without the held-out stores

How often the paper's record mechanisms (Table 1, "Record mechanisms") occur in real stores, and distributions for the
store simulator. Results: `base_rates.md` / `base_rates.csv` and `calibration.md` / `calibration_tables.csv`, in the same
formats as the first run (`../base_rates`). What changed and by how much: `CHANGES_FROM_FIRST_RUN.md`.

This run repeats the first run's pipeline with one change: the store list leaves out the 130 held-out stores, whose
October 2026 records form the held-out real-store test splits, so the public simulator is calibrated without them.

## Window and stores

- **Window:** orders created 1–30 October 2026 UTC (30 days), as the rows stood at export (1 December 2026; the table holds
  each order's current state). October was chosen so every order is at least 31 days old at export (approvals have
  lapsed or been captured, labels have had 14+ days to scan, failed refunds have had time to be retried) and to stay
  clear of Black Friday. Rates may differ in peak season.
- **Stores:** the 538 stores in `_stores_in_list.sqlfrag`: the first run's 668 connected stores (`../../stores.csv`)
  minus the 130 in `../base_rates/heldout_merchants.txt` (`build_store_list.py`). 536 had orders in the window: 9,070,016
  orders (9,067,576 non-test). Per-store distributions use the 492 stores with at least 100 orders. Mechanism 12 uses a
  random sample of 40 of the 452 stores with at least 300 orders (seed 20261202, the first run's method;
  `draw_m12_sample.py`, `m12_sample_stores.csv`) because it needs each store's full history.
- **Scalar 90-day scans** (2 September–30 November) are used only for the date checks of mechanisms 8 and 10
  (`qC90_period_totals.sql`).
- **Amounts** are in each shop's currency (525 of 538 stores use USD); pooled amounts are summed over USD stores only.

## Store keys

`_stores_in_list.sqlfrag` (sorted by merchant id) is the only file here that holds merchant ids. Everywhere else a store
appears by its store key, `s001`–`s538`, its position in that list (`store_keys.py`); the per-store tables keep the
column name `merchant_id` but hold the key, so the simulator reads them unchanged. `_per_store_merged.csv` also carries
the three 90-day `stores.csv` columns the simulator joins by merchant id (`cancelled`, `with_code`, `gift_card_pay`).

## What each proxy can and cannot show

| # | Mechanism | Can show | Cannot show |
|---|---|---|---|
| 1 | Typed payment | every successful payment on a manual, offline or merchant-named gateway, and whether that order's note, tags or gateway name carry replacement shorthand | shorthand written only on the original order, or not at all; whether money really moved on an unflagged typed payment |
| 2 | Lapsed approval | approvals never captured or voided, whether the order was later "paid" by hand, and its displayed status | the exact expiry date per card network (all counted approvals are over 7 days old, most over 30) |
| 3 | Failed refund | exact: failed refund transactions, later retries, the reduced current totals | why it failed beyond the error code |
| 4 | Exchange | $0 or unpaid orders and refund notes that say "exchange" | exchanges with no tag, note or exchange-app source; which refund belongs to which new order |
| 5 | Add-on / edit | edited orders, totals that grew after checkout, payments created after checkout, the post-purchase signature | which line was added or removed and when (no line-level timestamps); declined add-ons removed before payment |
| 6 | Unscanned label | labels with no carrier event after 14 days, where the store's feed for that carrier works | carriers and 3PLs that feed no events (excluded); scans lost in the feed (counted) |
| 7 | False fulfillment | a later fulfillment reusing an earlier fulfillment's tracking number on the same order | which lines (no fulfillment line items); false fulfillments with fresh or no tracking |
| 8 | Imported history | records created more than 2 days after the order date, and their effect on a period total | whether a store migrated before the window (migrations are one-off), so lifetime prevalence is higher |
| 9 | Price adjustment | refunds whose note names a price adjustment | price adjustments with no note, which are most of them (strong under-count) |
| 10 | Late sync | exact: marketplace orders created hours or days after they were placed | nothing material; "marketplace" is defined by gateway and source names |
| 11 | Test order | exact flag, plus test-gateway payments without the flag | — |
| 12 | Summary column | where `customer_number_of_orders` disagrees with the customer's orders in the table, and why (later orders vs missing history) | history older than the table (10 of 40 sample stores start in 2026) |

## Files

- `build_sql.py` writes the main queries from shared fragments (window, store list, gateway classes, keyword patterns):
  `qA_txn_mechanisms.sql` (mechanisms 1, 2, 3, 4, 5, 9, 11), `qB_fulfillment_mechanisms.sql` and
  `qB2_unscanned_by_carrier.sql` (6, 7), `qC_dates_sources_calibration.sql` (8, 10 and calibration),
  `qC90_period_totals.sql` (money check for 8 and 10), `qD_line_items_calibration.sql`, `qF_gateways_per_store.sql`, and
  their single-store validation twins `v*_1store.sql`.
- Exploratory and supporting queries: `q01_gateway_inventory`, `q02_refund_note_templates`, `q03_zero_total_tags_sources`,
  `q04_import_signal_values`, `q05_lag_over_2d_sources`, `q06_typed_and_exchange_sources`, `qE_summary_column_sample`,
  and validations `v01`–`v07`, `vA_*`, `vB_*`, `vE_*` (the first run's validation stores, none of them held out: store
  keys s032, s015, s291, s060, s119, and the first sample store for `vE`). Every `.sql` has its `.csv` output beside it.
- `classify_gateways.py` → `gateway_classes.csv` (class of every gateway name seen in the window at this run's stores).
- `summarize.py` → `base_rates.csv`, `_per_store_merged.csv` (one row per store, all counts), `_meta.json`.
- `calibrate.py` → `calibration_tables.csv`.
- `md_numbers.py` prints every number quoted in the two pages (run on `../base_rates` it reproduces the first run's pages);
  `compare_runs.py` prints the first-run comparison tables in `CHANGES_FROM_FIRST_RUN.md`.
- `cost_log.sql` / `cost_log.csv`: bytes billed by every query of this run.

To re-run (from this folder, with `PY=../../venv/bin/python`):

1. `$PY build_store_list.py`
2. `$PY run_sql.py 00_schema.sql`, `$PY run_sql.py q01_gateway_inventory.sql`, `$PY classify_gateways.py`, `$PY build_sql.py`
3. `$PY run_sql.py <file>` for `q02`–`q06` and `qA`, then `$PY draw_m12_sample.py`
4. `$PY run_sql.py <file>` for `qB`, `qB2`, `qC`, `qC90`, `qD`, `qF`, `qE` and every `v*` file
5. `$PY summarize.py`, `$PY calibrate.py`, then `$PY run_sql.py cost_log.sql` (change its start time first)

`run_sql.py` runs a file through `../../bin/bq.sh` with a 10 GB cap (50 GB for `qE` and `vE`), filling in the store list,
the sample and single validation stores only in the query text it sends. Before it writes the `.csv` it replaces merchant
ids by store keys and masks store names (`[store]`), emails (`[email]`), corporate-gifting client accounts used as gateway
names (`CLIENT01-XXXXXXX`, …) and, in per-order validation listings, order names (`o001`, …).

## Cost and privacy

- 33 pipeline queries billed 77.6 GB (`cost_log.csv`, which also lists a free stdin test and the first cost-log run; the
  final cost-log run adds about 0.02 GB). All-store scans read nested columns for 30 days only and scalar columns for 90
  days only. 46.1 GB is mechanism 12: its long-window scan of 40 stores (33.2 GB) and its single-store validation
  (12.9 GB) are billed at close to their full upper bound.
- No customer name, email, phone, address or IP column was selected. `customer_id` is used only inside aggregates for
  mechanism 12. Order notes are matched by REGEXP and only counts leave BigQuery. Refund-note templates (lower-cased,
  digits replaced) were output only when frequent: 3+ uses at the one validation store, 20+ uses or 2+ stores network-wide.
  Tag values were listed only when frequent (20+ orders or 2+ stores). Gateway names had emails, handles and long digit
  runs masked in the query, and store names and client accounts masked by `run_sql.py`. Of the two store-named gateways,
  one has no successful payment or approval in the window and the other is a store-credit tender, a class no query
  lists by name, so masking them changes no number.
  No file other than `_stores_in_list.sqlfrag` holds a merchant id, a store name, customer data or an email.

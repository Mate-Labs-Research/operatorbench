# Base rates of record mechanisms in real stores

Window: orders created 1–30 October 2026 (UTC, 30 days), read as they stood at export (1 December 2026). Stores: the 538
connected stores in `stores.csv` that are not held out (the 130 stores whose October records form the held-out real-store
test splits are left out); 536 had orders in the window (9,070,016 orders, 9,067,576 non-test). Mechanism 12 uses a random
sample of 40 of those stores. Every number is an aggregate; the per-store rows are in `_per_store_merged.csv` (stores by
store key, not merchant id) and the machine-readable version of this page is `base_rates.csv`.

How to read the columns:

- **Pooled**: instances per 1,000 non-test orders, all stores together (dominated by the largest stores).
- **Store median / p90**: per-store rate per 1,000 orders, over the 492 stores with at least 100 orders in the window.
  Most mechanisms are absent at most stores, so the median is often 0; **If any** gives the median and p90 among those
  492 stores that have at least one instance.
- **Stores ≥1**: share of the 536 stores with at least one instance in the 30 days.
- **Money**: for mechanisms that move a total, the share of stores (those where the quantity is nonzero: 532, or 509
  for refund totals) whose 30-day status-trusting total differs from the corrected total by more than 0.01 (shop
  currency) and by more than 0.5%. Each mechanism's quantity is defined below. Pooled amounts are summed over USD stores
  only (525 of 538).

## Summary

| # | Mechanism (operational definition below) | Count | Pooled /1k | Store median / p90 | If any: median / p90 | Stores ≥1 | Money > 0.01 / > 0.5% | Definition quality |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1a | Typed payment on an order with replacement or reship shorthand | 1,533 | 0.17 | 0 / 0.29 | 0.48 / 3.5 | 14.9% | 15.0% / 0.8% | proxy, likely under |
| 1b | Typed payment with no shorthand (phone, wire, cash, app "manual") | 52,295 | 5.77 | 0.22 / 24.2 | 2.0 / 44.1 | 56.0% | n/a | exact count; legitimacy unknown |
| 1b′ | same, staff-facing orders only (web, draft, POS) | 17,697 | 1.95 | 0 / 6.7 | 0.89 / 17.7 | 45.0% | n/a | exact count |
| 2 | Lapsed approval (approval > 7 days old, never captured or voided) | 2,280 | 0.25 | 0 / 0.27 | 0.29 / 5.2 | 17.7% | see 2-L1 | exact on the records |
| 2-L1 | …and at least half of it never collected | 2,056 | 0.23 | 0 / 0.22 | 0.31 / 5.7 | 16.2% | 5.5% / 0.6% | exact on the records |
| 2-typed | …later "paid" by a typed payment | 79 | 0.009 | 0 / 0 | 0.86 / 8.6 | 1.5% | (in 2-L1) | exact on the records |
| 3 | Failed refund (REFUND transaction with status FAILURE) | 489 | 0.054 | 0 / 0.15 | 0.14 / 1.1 | 19.8% | see 3′ | exact on the records |
| 3′ | …never retried | 393 | 0.043 | 0 / 0.12 | 0.13 / 0.74 | 18.7% | 19.0% / 0.6% | exact on the records |
| 4a | Exchange: $0 order tagged / sourced as an exchange | 28,133 | 3.10 | 0 / 11.3 | 4.6 / 37.5 | 30.8% | n/a | proxy, likely under |
| 4b | Exchange order with a positive total and no money collected | 43,420 | 4.79 | 0 / 9.1 | 7.5 / 45.1 | 19.2% | n/a | proxy |
| 4c | Refund record whose note mentions an exchange | 7,031 | 0.78 | 0 / 0.09 | 0.19 / 2.2 | 13.4% | n/a | proxy, likely under |
| 5a | Edited order (`edited` = true) | 384,400 | 42.4 | 14.8 / 125.2 | 17.5 / 129.3 | 89.2% | n/a | exact flag |
| 5b | Total grew after checkout (`total_price` > `original_total_price`) | 128,888 | 14.2 | 2.5 / 31.4 | 7.2 / 41.1 | 68.7% | 69.2% / 27.8% | exact on the records |
| 5c | Any payment created > 1 min after `processed_at` | 332,960 | 36.7 | 3.6 / 101.5 | 7.7 / 144.3 | 73.1% | n/a | exact; broad |
| 5d | Post-purchase add-on signature (web order, payment 1–30 min later) | 38,939 | 4.29 | 0 / 8.3 | 2.2 / 14.7 | 40.1% | (in 5b) | proxy |
| 6 | Unscanned label (no carrier event ≥ 14 days after the label) | 35,124 | 3.87 | 1.3 / 11.5 | 1.8 / 13.3 | 72.8% | n/a | proxy, direction unclear |
| 7 | Tracking number reused ≥ 24 h after an earlier fulfillment | 1,232 | 0.14 | 0 / 0.53 | 0.48 / 4.1 | 20.0% | n/a | proxy, likely under |
| 8 | Back-dated record (`created_at` > `processed_at` + 2 days) | 21,572 | 2.38 | 0 / 0.06 | 0.73 / 30.1 | 11.2% | 5.3% / 1.3% | proxy, mixed |
| 9 | Price adjustment noted on a refund | 1,155 | 0.13 | 0 / 0.26 | 0.29 / 2.8 | 16.8% | 17.7% / 3.3% | proxy, strongly under |
| 10 | Late sync: marketplace order created > 1 h after it was placed | 155,614 | 17.2 | 0 / 15.6 | 10.6 / 130.1 | 21.5% | 9.0% / 0.38% | exact on the records |
| 11 | Test order (`test` = true) | 2,440 | 0.27 | 0 / 0 | 0.41 / 401.1 | 3.5% | 1.3% / 0.8% | exact flag |
| 12 | New-customer flag from `customer_number_of_orders` disagrees with history (40 stores) | 162,871 | 100.9 | 83.0 / 259.5 | — | 100% | n/a | proxy |

The rarest mechanisms in the paper's table are rare in the wild: a typed payment on a replacement order is 0.17 per 1,000
orders, a failed refund 0.05, and a lapsed approval later typed as paid 0.009. Each still turns up at 1.5–20% of stores in
a single month. The common ones are edits and add-ons (5), late marketplace sync (10), unscanned labels (6) and the
summary-column effect (12).

## Definitions, sub-splits and bias

"Typed" gateway means a successful SALE or CAPTURE with amount > 0 on a gateway classed as Shopify `manual` (including app
variants such as `manual (…)`), an offline generic tender (cash, COD, bank deposit, wire, ACH, invoice / credit terms,
external card terminal, "No Charge", …) or another merchant-named method. Card, wallet and BNPL processors, gift cards,
store credit, Shop Cash, exchange or returns credits, marketplace gateways and the test gateway are not typed. The class
of every gateway name seen in the window is in `gateway_classes.csv` (built by `classify_gateways.py` from
`q01_gateway_inventory.csv`). "Collected" means successful SALE/CAPTURE money on any gateway that is not typed and not the
test gateway.

### 1. Typed payments (`qA_txn_mechanisms.sql`)

- **Definition.** Non-test orders with at least one typed payment. Split by whether the order carries replacement shorthand:
  `FOC`, `N/C`, `RS` (case-sensitive word), "no charge" / "free of charge", `replac*` (and Spanish `reposici*`),
  `re-?ship*`, `re-?send*` / `resent`, `warranty`, matched by REGEXP on the order note and tags, or the typed gateway's own
  name (e.g. "…Reorders", "No Charge").
- **Result.** 53,828 orders (5.9 per 1,000) at 312 stores carry a typed payment, worth 1.22% of order totals at USD stores.
  Only 1,533 (2.8%) have replacement shorthand. Evidence sits in tags (949 orders), notes (820) and gateway names
  (205, two stores). `replac*` accounts for 1,188 of the flagged orders; `FOC` and `N/C` never occur on a typed order and
  `RS` once. Across all orders, shorthand appears on 49,402 orders (5.4 per 1,000, half of stores), but 68% of those
  are $0 orders and only 2.7% carry a typed payment: **most real stores send free replacements as $0 orders, not as typed
  payments.**
- **Where typed payments come from.** Staff-facing orders: POS (6,016 orders, mostly cash, 48 stores), web orders paid
  later by hand (7,533, 76 stores), draft orders (4,985, 205 stores). App-created orders: B2B and retail-partner channels
  (department-store and Target+ channels), Shopify Collective supplier orders (3,639, 82 stores), bulk uploads, and an
  exchange app (`q06_typed_and_exchange_sources.csv`).
- **Money.** Status-trusting total = sum of `total_price` over non-test orders displayed PAID / PARTIALLY_REFUNDED /
  REFUNDED. Corrected total = minus the typed amount (capped at the order total) on flagged orders. 15.0% of stores differ
  by more than 0.01; 0.8% by more than 0.5%; among affected stores the median gap is 0.05% of the paid total.
- **Bias.** Under: the shorthand is often only on the original order (which this definition cannot link), and many free
  replacements are typed with no note at all, so 1b also contains some. Over: "replace" or "warranty" can be customer
  wording or a purchased protection plan. 1a-staff (web, draft and POS orders only) is 837 orders, 0.09 per 1,000, at
  10.8% of stores.

### 2. Lapsed approvals

- **Definition (L0).** Non-test orders with a successful AUTHORIZATION on a processor gateway, created more than 7 days
  before 1 December 2026, with no successful CAPTURE or VOID whose `parent_transaction_id` points to it. Approvals on
  blank or app gateways are excluded: one integration creates every order as a lone approval on a blank gateway and the
  admin shows it PAID (10,877 orders at that one store, counted in the first run, would otherwise dominate).
- **L1.** L0, and at least half of the largest lapsed approval was never collected by any processor, tender or marketplace
  payment. This removes duplicate re-authorisations whose money was captured under another approval (common after edits).
- **Result.** L0 2,280, L1 2,056 (0.23 per 1,000) at 16.2% of stores. Of L1: 197 cancelled; 72 later show a typed payment
  (79 for L0, 3.5% of L0, at 8 stores, one store holding 39% of them); 1,787 (87%) are open and still uncollected, 368 of
  them shipped. 1,391 still display AUTHORIZED and 161 EXPIRED, so **a status-trusting count of "capturable approvals"
  includes about 1,390 dead approvals worth $129k at 52 stores.**
- **Money.** Same paid total as 1; corrected = minus the uncollected part of L1 orders that display as paid. 5.5% of stores
  differ by more than 0.01, 0.6% by more than 0.5%.
- **Bias.** L0 overstates (duplicate approvals); L1 is close to exact on the records. The ">7 days" rule is conservative for
  PayPal and Klarna (longer honour periods), but every approval counted here is at least 7 days old and most are over 30.

### 3. Failed refunds

- **Definition.** Non-test orders with a REFUND transaction with status FAILURE. "Retried" = a later successful REFUND of
  at least the failed amount on the same order.
- **Result.** 489 orders (578 failed transactions, many repeated attempts) at 19.8% of stores: 0.054 per 1,000 orders and
  **0.83 per 1,000 orders that have a refund record (0.08%)**. Among stores with any (and 100+ refunded orders), the median
  is 2.0 and the p90 20 per 1,000 refunded orders. 100 orders (20%) were refunded successfully later; 393 never were. 366
  still display PAID.
- **What the records say** (checked order by order on one store, `v06_failed_refunds_1store.csv`): the refund record exists
  with `total_refunded` = 0, the order's `total_refunded` and `net_payment` are unchanged, but `current_total_price` is
  reduced (382 of 489 orders). Net sales computed from current totals are therefore understated; refund totals from
  refund records are right.
- **Money.** Status-trusting = sum of `current_total_price`; corrected = plus the never-retried failed amount (each distinct
  failed amount once, capped at the order total). 19.0% of stores differ by more than 0.01, 0.6% by more than 0.5%.

### 4. Exchanges

- **4a.** Non-test orders with `total_price` = 0 and "exchang" in tags, note or source name: 28,133 (3.1 per 1,000) at 31%
  of stores. Under-counts exchange apps that do not tag.
- **4b.** Exchange-signal orders with a positive total and nothing collected: 43,420 (4.8 per 1,000) at 19% of stores; 93%
  come from one returns and exchange app (source id 1662707, 76 stores) whose exchange orders carry no successful payment. These are "$0-net" exchanges that show a full order total.
- **4c.** Refund records whose note mentions an exchange: 7,031 (0.78 per 1,000 orders, 11.1 per 1,000 refund records) at
  13.4% of stores; 5,724 of them are $0 records written by returns platforms at 7 stores ("…exchanges restocking without
  refund"): the record shows items returned and no money moved.
- Exchanges (4a + 4b) are 12.1% of orders with a refund record (pooled); among stores with any, the median is 14% and the
  p90 41%.
- **Money.** n/a for a paid total: the exchange order is $0 or unpaid, and the matching refund record is usually $0. The
  error is in units and return counts, not in money totals.

### 5. Add-ons and edits after checkout

- **5a.** `edited` = true: 4.2% of orders, at 89% of stores.
- **5b.** `total_price` > `original_total_price` + 0.01 (a line was added): 1.42% of orders; 99.96% of these are edited.
- **5c.** A successful SALE or AUTHORIZATION created more than 1 minute after `processed_at`: 3.7% of orders (1–30 min:
  132k; 30 min–24 h: 170k; > 24 h: 32k). Broad: includes app orders that record payment later and re-authorisations; 16% of
  these orders also grew.
- **5d.** Web orders with a processor or tender payment 1–30 minutes after `processed_at`: 0.43% of all orders, 0.92% of
  web orders, at 40% of stores. 98.6% of them grew and were edited: this is the post-purchase offer. Among stores that
  use one, the median is 0.4% and the p90 2.9% of web orders. Orders that grew without this signature (staff edits and
  similar): 1.00% of orders. Orders whose total shrank after checkout: 0.39%.
- **Money (5b).** Status-trusting = sum of `total_price`; corrected (checkout basket) = sum of `original_total_price` on
  grown orders. 69% of stores differ by more than 0.01 and **28% by more than 0.5%**; pooled gap 0.71%.
- **Bias.** The table has no line-level timestamps, so "a line was added" is inferred from the totals; a swap that keeps the
  total equal is missed (under).

### 6. Unscanned labels (`qB_fulfillment_mechanisms.sql`, `qB2_unscanned_by_carrier.sql`)

- **Definition.** SUCCESS fulfillments with a tracking number, created at least 14 days before export, with no
  `in_transit_at`, no `delivered_at` and a no-event display status (CONFIRMED, LABEL_PRINTED, LABEL_PURCHASED, FULFILLED,
  SUBMITTED). Counted only for USPS, UPS, FedEx, DHL, Canada Post, OnTrac / LaserShip and other national posts, and only
  in store × carrier groups where at least 50% of such labels do have carrier events (so the feed is working).
- **Result.** 8.0 per 1,000 tracked fulfillments (3.9 per 1,000 orders) at 73% of stores; per store median 2.3 and p90 20
  per 1,000 labels. Per-store figures (here and in the summary table) use the 458 stores with 100+ orders and at least 50
  such labels. By carrier (all groups): UPS 4.7, FedEx 11.8, USPS 6.8, DHL 17.6 per 1,000. 2.8% of unscanned labels
  are followed by a scanned fulfillment on the same order (a visible reship). With a 95% coverage cut the rate is 3.0 per
  1,000.
- **Bias.** Over: a scan the feed never delivered. Under: labels from 3PL or "other" carriers, where events are often not
  fed back (25% of all tracked labels have no event, mostly in those groups), are excluded.

### 7. False fulfillment proxy

- **Definition.** Orders where a SUCCESS fulfillment carries a tracking number that an earlier fulfillment of the same
  order already carried, and was created at least 24 hours after it. The table has no fulfillment line items, so this
  counts fulfillments, not lines.
- **Result.** 1,232 orders: 0.14 per 1,000 orders, 1.2 per 1,000 orders with 2+ fulfillments, at 20% of stores; 86.6% of
  the reused fulfillments show DELIVERED. Reuse within the same hour is far more common (101k fulfillments): one parcel
  recorded as several fulfillments, which is benign and excluded.
- **Bias.** Under: false fulfillments with no tracking or a fresh number are invisible. Over: a genuine second item packed
  into an already-labelled parcel a day later.

### 8. Imported history (`qC_dates_sources_calibration.sql`, `qC90_period_totals.sql`)

- **Definition.** Orders whose `created_at` is more than 2 days after `processed_at` (the README's import signature).
  Source and tag signals were tested: tags containing "import", "legacy", "netsuite" and the like mostly mark exports to
  other systems, not imported history (`q04_import_signal_values.csv`), so they are reported only as a sub-count.
- **Result.** 21,572 orders in October (2.4 per 1,000) at 11% of stores, 95% of them at 5 stores; per-store median lag 3.4
  days, maximum 682 days. In October they come from slow channel syncs (one app with 11,271 orders at 3 stores and a median lag of 8 days,
  TikTok Shop with a median lag of 41 days, Faire, Amazon, department-store channels; `q05_lag_over_2d_sources.csv`),
  not from a platform migration. Over 90 days: 1.6 per 1,000
  at 18.3% of stores; 31,387 orders back-dated by more than 30 days at 14 stores (2.6%); 2,488 from an import tool
  source at 5 stores.
- **Money.** October total of `total_price` by `created_at` (status-trusting) vs by `processed_at` (corrected), counting
  only orders with lag > 2 days. 5.3% of stores differ by more than 0.01, 1.3% by more than 0.5%.
- **Bias.** Mixed: includes channel lag (over, for "imports"), and migrations are one-off bursts, so a 30- or 90-day
  window under-states how many stores ever imported history (the README's network-wide $2B overstatement came from
  earlier imports).

### 9. Price adjustments

- **Definition.** Refund records whose note matches price adjust / match / drop / protect / diff, "sale price" or "price
  change", and does not mention return, restock, exchange, damage, defect, wrong item, missing, lost, not arrived, cancel,
  colour, size, switch or swap.
- **Result.** 1,155 refunds: 0.13 per 1,000 orders, 1.83 per 1,000 refund records, at 16.8% of stores.
- **Money.** Status-trusting returns = sum of refund records; corrected = minus price adjustments. 17.7% of stores differ
  by more than 0.01, 3.3% by more than 0.5%.
- **Bias.** Strongly under: most price adjustments carry no note, and this proxy cannot see them. A broad keyword version
  (price | adjust | match, 3,541 refunds) is not usable: it catches return reasons ("item doesn't match description") and
  authorisation true-ups ("this refund adjusts the difference between the original authorized amount…").

### 10. Late sync

- **Definition.** Marketplace orders (a payment gateway of TikTok Shop, Amazon, Walmart, eBay, Target+, SHEIN, Faire or
  other wholesale marketplaces, including TikTok's pass-through method names, or a marketplace source name) whose
  `created_at` is more than 1 hour after `processed_at`.
- **Result.** 155,614 orders: 17 per 1,000 orders, 158 per 1,000 marketplace orders, at 21% of stores. It is a property of
  the connector: among the 174 stores with at least 50 marketplace orders, 56% have none late, 15% have up to 5% late
  and 22% have more than half late. 10,005 were more than 24 h late; 36,527 landed on a different UTC date. Web orders are
  never late; other app orders were late 43,417 times.
- **Money.** October total by `created_at` vs by `processed_at`, counting orders with lag 1 h–2 days (any channel). 9.0% of
  stores differ by more than 0.01, 0.38% by more than 0.5%. Daily and store-time-zone totals move much more than monthly
  ones.

### 11. Test orders

- **Definition.** `test` = true. 2,440 orders (0.27 per 1,000) at 19 stores (3.5%). 332 orders at 4 stores were paid
  through the test gateway without the test flag.
- **Money.** Paid total including test orders displayed paid vs excluding them: 1.3% of stores differ by more than 0.01,
  0.8% by more than 0.5%.

### 12. Summary-column disagreement (`qE_summary_column_sample.sql`, 40 random stores with ≥ 300 October orders)

- **Definition.** For each customer with an October order: `customer_number_of_orders` on their latest October row vs the
  number of their orders in the store's full history in this table. For each October order: "new customer" by the column
  (= 1) vs "first order in history" (no earlier `processed_at` for that customer).
- **Result.** 1.33M customers, 1.61M orders. The column equals the history count for 95.3% of customers, is higher for 2.7%
  (history missing from the table) and lower for 1.9%. The new-customer flag disagrees on 101 per 1,000 orders (96.6 at
  the 26 stores whose table history starts in 2022 or earlier; store median 83, p90 260). **23% of truly-first orders
  carry a column value above 1**, and for 99% of those (long-history stores) the customer ordered again later: the
  column is the customer's lifetime count today, not at the time of the order. The opposite error (column = 1 despite an
  earlier order) occurred twice. Rows of one customer disagree with each other for 1.5% of customers with 2+ October
  orders. One sample store holds 70% of the sample's orders, so the pooled figures mostly describe it; without it the flag
  disagrees on 78 per 1,000 orders.
- **Bias.** Table history can be truncated (10 sample stores start in 2026), which inflates "column above history"; the
  long-history subset is the cleaner estimate.

## Files

Each `.sql` has its `.csv` output beside it. `v*` files are single-store validation runs; `q*` are the all-store runs.
`summarize.py` builds `base_rates.csv` from the `q*` outputs; `calibrate.py` builds `calibration_tables.csv`.

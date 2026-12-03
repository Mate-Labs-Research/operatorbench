# Calibration targets for the store simulator

Same window and stores as `base_rates.md`: orders created 1–30 October 2026, 536 stores with orders (the held-out stores
are left out). Per-store distributions use the 492 stores with at least 100 non-test orders unless stated. "Pooled" is all
orders together. Every row, with p10 / p25 / mean as well, is in `calibration_tables.csv`.

## Payment gateways

| Distinct gateway names per store (successful payments, 30 days) | median | p75 | p90 | stores with ≥ 1 |
|---|---:|---:|---:|---:|
| Typed (manual + offline generic + merchant-named) | 1 | 1 | 1 | 62% |
| Shopify `manual` | 1 | 1 | 1 | 59% |
| Offline generic names | 0 | 0 | 1 | 10% |
| Other merchant-named methods | 0 | 0 | 0 | 0.4% |
| Card / wallet / BNPL processors | 2 | 3 | 5 | 99.8% |
| All gateways | 5 | 7 | 10 | 100% |

A store almost never has more than one typed name: the typed method is `manual`, used for draft orders "marked as paid",
web orders settled by hand, and by apps that create orders. Generic typed names seen in the window, with the number of
stores using each:

| Name | Stores | Where it is used |
|---|---:|---|
| `manual` | 300 | draft, web and app-created orders |
| `cash` | 48 | POS |
| External Terminal - [card type] (four variants) | 1 per variant | POS (card charged on a separate terminal) |
| External Credit, External Payment | 1 each | POS |
| Bank Deposit | 1 | web and draft |
| Pay by Wire, Bank Transfer/Split Payment | 1 each | draft |
| ACH Payment | 1 | POS |
| Credit Terms | 1 | draft |
| Cash in Store | 1 | draft |
| No Charge | 1 | POS |
| Employee Payroll Deduction | 1 | web |
| Package Protection Reorders | 1 | app-created reships |

"Cash on Delivery (COD)", "Money Order" and "Check" did not occur in the window. A few stores also use app variants such as
`manual (…)` and brand-named POS methods; those are left out here.

## Notes, tags and refund notes

| Quantity | pooled | median | p75 | p90 | stores with any |
|---|---:|---:|---:|---:|---:|
| Orders with a note | 16.4% | 5.4% | 17.0% | 45.8% | 91% |
| Orders with a note > 20 characters | 15.3% | 3.9% | 12.7% | 37.2% | 90% |
| Orders whose note looks like a support log (cx, Zendesk, Gorgias, ticket, RMA) | 0.35% | 0 | 0.04% | 0.66% | 37% |
| Refund records with a note (stores with ≥ 20 refunds; p10 21.8%) | 69.6% | 76.5% | 90.9% | 97.2% | 100% |
| Orders with any tag | 88.5% | 98.9% | 100% | 100% | 99% |
| Distinct tags per store (30 days; p25 25) | — | 121 | 845 | 4,365 | 99% |

## Currencies and geography

- Shop currency: USD 525 stores, CAD 7, GBP 3, and 1 each of AUD, DKK, EUR.
- Presentment currencies per store in 30 days: median 1, p75 5, p90 14. Orders presented in a currency other than the shop
  currency: 3.93% pooled; 44% of stores have some, p90 7.2%.
- Home country (the store's most common shipping country): US for 483 of 492 stores, then CA 6, GB, DK, AU 1 each.
- Shipped orders going outside the home country: pooled 4.7%; store median 0.37%, p75 2.6%, p90 8.3%; 63% of stores
  ship abroad at least once.
- Shipping countries per store: median 2, p75 11, p90 29.
- US states per US store (codes including DC, territories and military): p10 42, median 51, p90 56. Non-US stores
  (9): median 11 provinces or regions.
- Orders with no shipping country (digital, pickup, POS): pooled 4.7%, median 0.06%, p90 11.6%.

## Order numbers

`number` sorted per store over non-test orders created in the window (orders back-dated by more than 2 days left out):

- Stores with at least one gap: 54%.
- Orders followed by a gap: pooled 0.85%, store median 0.01%, p75 0.25%, p90 1.4%.
- Missing numbers per 1,000 orders: pooled 14.6, median 0.13, p75 2.8, p90 22.1. Gaps are deleted orders or orders this
  table never received. Duplicate numbers: 4 orders in total.

## Catalog and baskets

| Quantity (30 days) | p10 | p25 | median | p75 | p90 |
|---|---:|---:|---:|---:|---:|
| Distinct products sold per store (`product_id`) | 19 | 41 | 103 | 364 | 1,040 |
| Distinct variants sold per store | 28 | 79 | 201 | 836 | 3,934 |
| Line items per order (store mean) | 1.16 | 1.37 | 1.79 | 2.28 | 2.93 |
| Units per order (store mean) | 1.25 | 1.55 | 2.04 | 2.78 | 3.83 |
| Orders with 2+ lines | 12% | 25% | 45% | 63% | 76% |

Lines on a subscription selling plan: 18% pooled (50% of stores have some). Lines whose product is no longer ACTIVE
today: 8.0% pooled, median 2.6%, p90 29%. This is a current-state field, so a simulator export should show it too.

## Order sources

| Source class | pooled share | store median share | p90 | stores using it |
|---|---:|---:|---:|---:|
| web (online store) | 46.4% | 70.3% | 94.7% | 98% |
| subscription contract renewals | 22.3% | 0 | 57.0% | 45% |
| marketplace (TikTok Shop, Amazon, Walmart, Target+, Faire, …) | 10.9% | 0.08% | 20.4% | 56% |
| other app (numeric app id) | 10.5% | 4.6% | 22.8% | 98% |
| other named channel | 7.2% | 0 | 5.8% | 39% |
| POS | 1.3% | 0 | 1.5% | 16% |
| draft order | 1.5% | 1.0% | 8.1% | 87% |

Distinct `source_name` values per store: median 7, p90 12.

## Fulfilment, refunds and other context

- Orders with 2+ fulfillments: pooled 11.6%, store median 3.0%, p90 45% (includes one parcel recorded as several
  fulfillments, which is common).
- Median hours from order to first fulfillment, per store: p25 14, median 20, p75 29, p90 51 (calendar hours).
- Share of tracked labels by carrier: DHL 13.5%, Amazon 12.6%, USPS 12.6%, UPS 11.5%, FedEx 9.1%, OnTrac / LaserShip 3.7%,
  other carriers and 3PL codes 35.6%. Carriers used for at least 5% of a store's labels: USPS at 240 stores, UPS 232,
  FedEx 185, DHL 104.
- Orders with a refund record: pooled 6.5%, median 4.5%, p90 17%. Refund transactions by gateway class: processors 78%,
  marketplace 13%, `manual` 5.4%, gift card / store credit 3.8%.
- Orders with `total_price` = 0: pooled 4.6%, median 2.8%, p90 16%.
- Edited orders: pooled 4.2%, median 1.5%, p90 13%.
- Orders with no customer (40-store sample): 0.58% pooled, median 0.

## Simulator parameters against what real stores show

Draws are from `storesim/world.py` (`make_config`). Where the simulator plants a mechanism deliberately above its natural
rate, this table gives the natural rate to report alongside it.

| Simulator parameter (current draw) | Observed (30 days) |
|---|---|
| `p_return` U(6%, 14%) of orders | orders with a refund record: 6.5% pooled, median 4.5%, p90 17% |
| `p_exchange` U(15%, 35%) of returns | exchange orders per refunded order: 12% pooled; 0 at most stores; among stores with any, median 14%, p90 41% |
| `p_failed_refund` U(3%, 7%) of refunds | **0.083% of refunded orders** pooled; among stores with any, median 0.20%, p90 2.0% (35–85× lower) |
| `p_replacement` U(0.2%, 0.5%) of orders; style gateway 2/3, tag 1/3 | replacement shorthand on 0.54% of orders, but 68% are $0 orders and 3% are typed as paid; typed replacements 0.02%; evidence in the gateway name at only 2 stores |
| `p_phone` U(1%, 2%) of orders | typed payments on web / draft / POS orders without shorthand: 0.20% pooled; 45% of stores have any; among them median 0.09%, p90 1.8% |
| `p_postpurchase` 0 for 1/3 of stores, else U(5%, 10%) of web orders | 40% of stores show post-purchase add-ons; among them median 0.4%, p90 2.9% of web orders |
| `p_postpurchase_decline` U(10%, 18%) | not observable directly; orders whose total shrank after checkout: 0.39% of all orders |
| `p_adjust` U(0.6%, 1.5%) of orders | price adjustments with a note: 0.013% of orders (a floor: most carry no note) |
| `p_edit_add` U(0.5%, 1.2%) of orders | totals grown without the add-on signature: 1.00% pooled, median 0.23%, p90 2.3% |
| `p_giftcard_pay` U(2%, 5%) | gift-card payments: 0.90% of orders pooled (90 days, `stores.csv`), median 0.12%, p90 1.5% |
| `p_split` U(4%, 9%) | orders with 2+ fulfillments: 11.6% pooled, median 3.0%, p90 45% |
| `p_guest` U(2%, 5%) | orders with no customer: 0.58% (sample) |
| `migrated_on` for 1/2 of stores | orders back-dated by more than 30 days: 2.6% of stores in 90 days (lifetime share is higher) |
| `never_scanned_on` for 3/4 of stores | 73% of stores have at least one unscanned label in 30 days; 8.0 per 1,000 labels |
| `false_fulfil_on` for 0.65 of stores | 20% of stores in 30 days; 0.14 per 1,000 orders |
| `has_pos` 30% | POS orders at 16% of stores |
| `has_wholesale` (draft orders) 50% | draft orders at 87% of stores, 1.5% of orders |
| `has_tiktok` 60% | marketplace orders at 56% of stores |
| `ship_days_median` U(0.8, 2.2) business days | median per store 20 calendar hours (p90 51) to the first fulfillment |
| `LEGIT_MANUAL_GATEWAYS` wire, bank deposit, check; `REPLACEMENT_GATEWAYS` named replacement methods | real typed payments are overwhelmingly `manual` and POS `cash`; named replacement gateways are rare (2 stores) |
| Lapsed approvals (manual capture for 1/3 of stores) | 0.23 per 1,000 orders; 16% of stores in 30 days; only 3.5% of lapsed approvals are later typed as paid, 87% stay uncollected |
| Late marketplace sync | 16% of marketplace orders > 1 h late; per connector it is all-or-nothing (56% of stores none, 22% more than half) |
| Summary column | `customer_number_of_orders` > 1 on 23% of truly-first orders (current lifetime count) |

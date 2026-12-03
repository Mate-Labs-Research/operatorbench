# Solution note: d1023_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 207336.7
- `card_sales_from_month_orders`: 156132.65
- `card_sales_from_earlier_orders`: 71634.19
- `processing_fees`: 7322.83
- `refunds`: 11962.04
- `chargebacks`: 1145.27

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 156132.65 (true) to 157122.59 (if believed), `card_sales_from_earlier_orders` from 71634.19 (true) to 70644.25 (if believed)
- **failed_payout** moves `deposited` from 207336.7 (true) to 265228.26 (if believed)
- **payout_sent** moves `deposited` from 207336.7 (true) to 342572.99 (if believed), `card_sales_from_month_orders` from 156132.65 (true) to 300420.46 (if believed), `processing_fees` from 7322.83 (true) to 11990.96 (if believed), `refunds` from 11962.04 (true) to 16387.77 (if believed), `chargebacks` from 1145.27 (true) to 1102.93 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 156132.65 (true) to 227766.84 (if believed), `card_sales_from_earlier_orders` from 71634.19 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1145.27 (true) to 830.27 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1007_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 120454.29
- `card_sales_from_month_orders`: 123835.47
- `card_sales_from_earlier_orders`: 17045.58
- `processing_fees`: 4617.23
- `refunds`: 14575.61
- `chargebacks`: 1233.92

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 123835.47 (true) to 125286.02 (if believed), `card_sales_from_earlier_orders` from 17045.58 (true) to 15595.03 (if believed)
- **failed_payout** moves `deposited` from 120454.29 (true) to 125089.47 (if believed)
- **payout_sent** moves `deposited` from 120454.29 (true) to 120879.91 (if believed), `card_sales_from_month_orders` from 123835.47 (true) to 128467.98 (if believed), `card_sales_from_earlier_orders` from 17045.58 (true) to 13516.14 (if believed), `processing_fees` from 4617.23 (true) to 4653.08 (if believed), `refunds` from 14575.61 (true) to 15217.21 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 123835.47 (true) to 140881.05 (if believed), `card_sales_from_earlier_orders` from 17045.58 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1233.92 (true) to 1053.92 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

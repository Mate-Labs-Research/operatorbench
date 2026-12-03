# Solution note: d1038_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 103189.72
- `card_sales_from_month_orders`: 90542.09
- `card_sales_from_earlier_orders`: 31095.62
- `processing_fees`: 4120.66
- `refunds`: 14254.17
- `chargebacks`: 73.16

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 90542.09 (true) to 91043.26 (if believed), `card_sales_from_earlier_orders` from 31095.62 (true) to 30594.45 (if believed)
- **payout_sent** moves `deposited` from 103189.72 (true) to 125978.77 (if believed), `card_sales_from_month_orders` from 90542.09 (true) to 119624.61 (if believed), `processing_fees` from 4120.66 (true) to 5119.81 (if believed), `refunds` from 14254.17 (true) to 19523.78 (if believed), `chargebacks` from 73.16 (true) to 97.87 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 90542.09 (true) to 121637.71 (if believed), `card_sales_from_earlier_orders` from 31095.62 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 73.16 (true) to 13.16 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

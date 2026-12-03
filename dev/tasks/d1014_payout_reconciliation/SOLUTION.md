# Solution note: d1014_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 439943.68
- `card_sales_from_month_orders`: 326517.51
- `card_sales_from_earlier_orders`: 148868.88
- `processing_fees`: 14657.24
- `refunds`: 17226.88
- `chargebacks`: 3558.59

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 326517.51 (true) to 329745.42 (if believed), `card_sales_from_earlier_orders` from 148868.88 (true) to 145640.97 (if believed)
- **payout_sent** moves `deposited` from 439943.68 (true) to 360027.27 (if believed), `card_sales_from_earlier_orders` from 148868.88 (true) to 63394.68 (if believed), `processing_fees` from 14657.24 (true) to 12033.0 (if believed), `refunds` from 17226.88 (true) to 14293.33 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 326517.51 (true) to 475386.39 (if believed), `card_sales_from_earlier_orders` from 148868.88 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 3558.59 (true) to 3303.59 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

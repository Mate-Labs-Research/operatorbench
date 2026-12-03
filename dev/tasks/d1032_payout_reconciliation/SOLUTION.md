# Solution note: d1032_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 199462.03
- `card_sales_from_month_orders`: 161730.57
- `card_sales_from_earlier_orders`: 48903.56
- `processing_fees`: 6767.29
- `refunds`: 4241.16
- `chargebacks`: 163.65

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 161730.57 (true) to 165496.01 (if believed), `card_sales_from_earlier_orders` from 48903.56 (true) to 45138.12 (if believed)
- **failed_payout** moves `deposited` from 199462.03 (true) to 238811.8 (if believed)
- **payout_sent** moves `deposited` from 199462.03 (true) to 278861.2 (if believed), `card_sales_from_month_orders` from 161730.57 (true) to 246780.09 (if believed), `processing_fees` from 6767.29 (true) to 9512.58 (if believed), `refunds` from 4241.16 (true) to 6875.22 (if believed), `chargebacks` from 163.65 (true) to 434.65 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 161730.57 (true) to 210634.13 (if believed), `card_sales_from_earlier_orders` from 48903.56 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 163.65 (true) to 118.65 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

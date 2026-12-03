# Solution note: d1028_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 217909.61
- `card_sales_from_month_orders`: 139231.99
- `card_sales_from_earlier_orders`: 93120.35
- `processing_fees`: 7259.6
- `refunds`: 6215.13
- `chargebacks`: 968.0

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 139231.99 (true) to 139584.11 (if believed), `card_sales_from_earlier_orders` from 93120.35 (true) to 92768.23 (if believed)
- **failed_payout** moves `deposited` from 217909.61 (true) to 253263.55 (if believed), `card_sales_from_earlier_orders` from 93120.35 (true) to 64913.66 (if believed), `processing_fees` from 7259.6 (true) to 6376.58 (if believed), `refunds` from 6215.13 (true) to 5758.01 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 139231.99 (true) to 232352.34 (if believed), `card_sales_from_earlier_orders` from 93120.35 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 968.0 (true) to 953.0 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

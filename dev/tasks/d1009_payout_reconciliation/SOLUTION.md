# Solution note: d1009_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 134701.25
- `card_sales_from_month_orders`: 75545.32
- `card_sales_from_earlier_orders`: 66666.0
- `processing_fees`: 4708.51
- `refunds`: 829.14
- `chargebacks`: 1972.42

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 75545.32 (true) to 76234.08 (if believed), `card_sales_from_earlier_orders` from 66666.0 (true) to 65977.24 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 66666.0 (true) to 38625.66 (if believed), `processing_fees` from 4708.51 (true) to 3777.07 (if believed), `refunds` from 829.14 (true) to 577.48 (if believed), `chargebacks` from 1972.42 (true) to 1523.96 (if believed)
- **payout_sent** moves `deposited` from 134701.25 (true) to 191616.56 (if believed), `card_sales_from_month_orders` from 75545.32 (true) to 135457.24 (if believed), `processing_fees` from 4708.51 (true) to 6772.74 (if believed), `refunds` from 829.14 (true) to 1231.95 (if believed), `chargebacks` from 1972.42 (true) to 2501.99 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 75545.32 (true) to 142211.32 (if believed), `card_sales_from_earlier_orders` from 66666.0 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1972.42 (true) to 1552.42 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

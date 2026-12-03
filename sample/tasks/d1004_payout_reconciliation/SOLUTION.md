# Solution note: d1004_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 30966.99
- `card_sales_from_month_orders`: 29848.92
- `card_sales_from_earlier_orders`: 3265.78
- `processing_fees`: 1207.59
- `refunds`: 516.92
- `chargebacks`: 423.2

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 29848.92 (true) to 29950.07 (if believed), `card_sales_from_earlier_orders` from 3265.78 (true) to 3164.63 (if believed)
- **payout_sent** moves `deposited` from 30966.99 (true) to 30546.63 (if believed), `card_sales_from_month_orders` from 29848.92 (true) to 30626.44 (if believed), `card_sales_from_earlier_orders` from 3265.78 (true) to 2052.69 (if believed), `processing_fees` from 1207.59 (true) to 1192.38 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 29848.92 (true) to 33114.7 (if believed), `card_sales_from_earlier_orders` from 3265.78 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 423.2 (true) to 318.2 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

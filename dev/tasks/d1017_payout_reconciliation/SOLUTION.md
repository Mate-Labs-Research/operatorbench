# Solution note: d1017_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 2463403.81
- `card_sales_from_month_orders`: 1924000.21
- `card_sales_from_earlier_orders`: 698065.78
- `processing_fees`: 77215.13
- `refunds`: 73050.12
- `chargebacks`: 8396.93

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 1924000.21 (true) to 1955416.08 (if believed), `card_sales_from_earlier_orders` from 698065.78 (true) to 666649.91 (if believed)
- **payout_sent** moves `deposited` from 2463403.81 (true) to 2117179.96 (if believed), `card_sales_from_earlier_orders` from 698065.78 (true) to 323995.79 (if believed), `processing_fees` from 77215.13 (true) to 66163.73 (if believed), `refunds` from 73050.12 (true) to 57246.12 (if believed), `chargebacks` from 8396.93 (true) to 7406.19 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 1924000.21 (true) to 2622065.99 (if believed), `card_sales_from_earlier_orders` from 698065.78 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 8396.93 (true) to 8126.93 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

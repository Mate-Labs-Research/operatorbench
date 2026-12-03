# Solution note: d1029_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 144341.29
- `card_sales_from_month_orders`: 155046.16
- `card_sales_from_earlier_orders`: 19019.78
- `processing_fees`: 5527.42
- `refunds`: 22780.18
- `chargebacks`: 1417.05

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 155046.16 (true) to 156515.08 (if believed), `card_sales_from_earlier_orders` from 19019.78 (true) to 17550.86 (if believed)
- **failed_payout** moves `deposited` from 144341.29 (true) to 148985.12 (if believed)
- **payout_sent** moves `deposited` from 144341.29 (true) to 145899.61 (if believed), `card_sales_from_month_orders` from 155046.16 (true) to 159915.58 (if believed), `card_sales_from_earlier_orders` from 19019.78 (true) to 15460.37 (if believed), `processing_fees` from 5527.42 (true) to 5568.41 (if believed), `refunds` from 22780.18 (true) to 22490.88 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 155046.16 (true) to 174065.94 (if believed), `card_sales_from_earlier_orders` from 19019.78 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1417.05 (true) to 1177.05 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

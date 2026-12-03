# Solution note: d1010_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 102338.3
- `card_sales_from_month_orders`: 93227.07
- `card_sales_from_earlier_orders`: 14648.87
- `processing_fees`: 3786.33
- `refunds`: 1399.12
- `chargebacks`: 352.19

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 93227.07 (true) to 93655.49 (if believed), `card_sales_from_earlier_orders` from 14648.87 (true) to 14220.45 (if believed)
- **failed_payout** moves `deposited` from 102338.3 (true) to 105491.33 (if believed)
- **payout_sent** moves `deposited` from 102338.3 (true) to 99959.7 (if believed), `card_sales_from_month_orders` from 93227.07 (true) to 100006.19 (if believed), `card_sales_from_earlier_orders` from 14648.87 (true) to 5225.65 (if believed), `processing_fees` from 3786.33 (true) to 3683.01 (if believed), `refunds` from 1399.12 (true) to 1331.08 (if believed), `chargebacks` from 352.19 (true) to 258.05 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 93227.07 (true) to 107875.94 (if believed), `card_sales_from_earlier_orders` from 14648.87 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 352.19 (true) to 187.19 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

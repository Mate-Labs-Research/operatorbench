# Solution note: d1036_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 265002.7
- `card_sales_from_month_orders`: 140507.42
- `card_sales_from_earlier_orders`: 137399.5
- `processing_fees`: 8724.97
- `refunds`: 3562.34
- `chargebacks`: 616.91

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 140507.42 (true) to 142078.43 (if believed), `card_sales_from_earlier_orders` from 137399.5 (true) to 135828.49 (if believed)
- **payout_sent** moves `deposited` from 265002.7 (true) to 335690.96 (if believed), `card_sales_from_month_orders` from 140507.42 (true) to 214639.55 (if believed), `processing_fees` from 8724.97 (true) to 11033.52 (if believed), `refunds` from 3562.34 (true) to 4697.66 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 140507.42 (true) to 277906.92 (if believed), `card_sales_from_earlier_orders` from 137399.5 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 616.91 (true) to 541.91 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

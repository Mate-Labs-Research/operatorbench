# Solution note: d1006_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 31198.48
- `card_sales_from_month_orders`: 28683.83
- `card_sales_from_earlier_orders`: 4200.1
- `processing_fees`: 1032.13
- `refunds`: 610.29
- `chargebacks`: 43.03

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 28683.83 (true) to 29172.56 (if believed), `card_sales_from_earlier_orders` from 4200.1 (true) to 3711.37 (if believed)
- **failed_payout** moves `deposited` from 31198.48 (true) to 35095.77 (if believed)
- **payout_sent** moves `deposited` from 31198.48 (true) to 33719.03 (if believed), `card_sales_from_month_orders` from 28683.83 (true) to 32238.73 (if believed), `card_sales_from_earlier_orders` from 4200.1 (true) to 3261.21 (if believed), `processing_fees` from 1032.13 (true) to 1112.53 (if believed), `refunds` from 610.29 (true) to 625.35 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 28683.83 (true) to 32883.93 (if believed), `card_sales_from_earlier_orders` from 4200.1 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 43.03 (true) to 28.03 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

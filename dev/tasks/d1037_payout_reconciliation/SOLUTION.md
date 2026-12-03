# Solution note: d1037_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 330549.95
- `card_sales_from_month_orders`: 305114.88
- `card_sales_from_earlier_orders`: 50541.6
- `processing_fees`: 10887.27
- `refunds`: 13556.62
- `chargebacks`: 662.64

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 305114.88 (true) to 311930.31 (if believed), `card_sales_from_earlier_orders` from 50541.6 (true) to 43726.17 (if believed)
- **failed_payout** moves `deposited` from 330549.95 (true) to 345272.87 (if believed)
- **payout_sent** moves `deposited` from 330549.95 (true) to 342100.95 (if believed), `card_sales_from_month_orders` from 305114.88 (true) to 343531.05 (if believed), `card_sales_from_earlier_orders` from 50541.6 (true) to 25176.86 (if believed), `processing_fees` from 10887.27 (true) to 11287.67 (if believed), `refunds` from 13556.62 (true) to 14656.65 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 305114.88 (true) to 355656.48 (if believed), `card_sales_from_earlier_orders` from 50541.6 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 662.64 (true) to 587.64 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

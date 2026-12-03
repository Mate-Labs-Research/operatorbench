# Solution note: d1019_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 3167.04
- `card_sales_from_month_orders`: 3125.3
- `card_sales_from_earlier_orders`: 317.57
- `processing_fees`: 105.53
- `refunds`: 170.3
- `chargebacks`: 0.0

## What moves the answer

- **failed_payout** moves `deposited` from 3167.04 (true) to 3477.25 (if believed)
- **payout_sent** moves `deposited` from 3167.04 (true) to 3604.31 (if believed), `card_sales_from_month_orders` from 3125.3 (true) to 3576.25 (if believed), `processing_fees` from 105.53 (true) to 119.21 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 3125.3 (true) to 3442.87 (if believed), `card_sales_from_earlier_orders` from 317.57 (true) to 0.0 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

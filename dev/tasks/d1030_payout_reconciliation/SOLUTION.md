# Solution note: d1030_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 1110724.87
- `card_sales_from_month_orders`: 1026277.88
- `card_sales_from_earlier_orders`: 139369.1
- `processing_fees`: 34568.37
- `refunds`: 14982.32
- `chargebacks`: 5371.42

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 1026277.88 (true) to 1037329.45 (if believed), `card_sales_from_earlier_orders` from 139369.1 (true) to 128317.53 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 1026277.88 (true) to 1165646.98 (if believed), `card_sales_from_earlier_orders` from 139369.1 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 5371.42 (true) to 5191.42 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

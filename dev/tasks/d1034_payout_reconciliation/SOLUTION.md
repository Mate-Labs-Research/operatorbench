# Solution note: d1034_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 373835.24
- `card_sales_from_month_orders`: 245074.12
- `card_sales_from_earlier_orders`: 147102.97
- `processing_fees`: 12459.32
- `refunds`: 5455.99
- `chargebacks`: 426.54

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 245074.12 (true) to 247927.07 (if believed), `card_sales_from_earlier_orders` from 147102.97 (true) to 144250.02 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 147102.97 (true) to 72305.48 (if believed), `processing_fees` from 12459.32 (true) to 10093.72 (if believed), `refunds` from 5455.99 (true) to 4689.35 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 245074.12 (true) to 392177.09 (if believed), `card_sales_from_earlier_orders` from 147102.97 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 426.54 (true) to 381.54 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

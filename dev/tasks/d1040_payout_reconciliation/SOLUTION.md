# Solution note: d1040_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 29260.93
- `card_sales_from_month_orders`: 24370.26
- `card_sales_from_earlier_orders`: 6328.95
- `processing_fees`: 979.41
- `refunds`: 305.6
- `chargebacks`: 153.27

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 24370.26 (true) to 24846.02 (if believed), `card_sales_from_earlier_orders` from 6328.95 (true) to 5853.19 (if believed)
- **payout_sent** moves `deposited` from 29260.93 (true) to 27367.53 (if believed), `card_sales_from_month_orders` from 24370.26 (true) to 26355.79 (if believed), `card_sales_from_earlier_orders` from 6328.95 (true) to 2397.45 (if believed), `processing_fees` from 979.41 (true) to 918.44 (if believed), `refunds` from 305.6 (true) to 314.0 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 24370.26 (true) to 30699.21 (if believed), `card_sales_from_earlier_orders` from 6328.95 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 153.27 (true) to 123.27 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

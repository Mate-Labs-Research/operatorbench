# Solution note: d1013_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 75676.01
- `card_sales_from_month_orders`: 64959.99
- `card_sales_from_earlier_orders`: 20028.78
- `processing_fees`: 2615.08
- `refunds`: 6851.75
- `chargebacks`: -154.07

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 64959.99 (true) to 66415.55 (if believed), `card_sales_from_earlier_orders` from 20028.78 (true) to 18573.22 (if believed)
- **failed_payout** moves `deposited` from 75676.01 (true) to 80487.94 (if believed)
- **payout_sent** moves `deposited` from 75676.01 (true) to 79430.01 (if believed), `card_sales_from_month_orders` from 64959.99 (true) to 72561.05 (if believed), `card_sales_from_earlier_orders` from 20028.78 (true) to 16228.46 (if believed), `processing_fees` from 2615.08 (true) to 2729.8 (if believed), `refunds` from 6851.75 (true) to 6373.94 (if believed), `chargebacks` from -154.07 (true) to 255.76 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 64959.99 (true) to 84988.77 (if believed), `card_sales_from_earlier_orders` from 20028.78 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from -154.07 (true) to -199.07 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

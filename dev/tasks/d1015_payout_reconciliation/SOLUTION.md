# Solution note: d1015_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 119875.67
- `card_sales_from_month_orders`: 115275.67
- `card_sales_from_earlier_orders`: 18102.66
- `processing_fees`: 4353.21
- `refunds`: 8596.9
- `chargebacks`: 552.55

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 115275.67 (true) to 118416.39 (if believed), `card_sales_from_earlier_orders` from 18102.66 (true) to 14961.94 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 18102.66 (true) to 14092.44 (if believed), `processing_fees` from 4353.21 (true) to 4221.33 (if believed), `refunds` from 8596.9 (true) to 8361.0 (if believed)
- **payout_sent** moves `deposited` from 119875.67 (true) to 116680.36 (if believed), `card_sales_from_month_orders` from 115275.67 (true) to 118409.85 (if believed), `card_sales_from_earlier_orders` from 18102.66 (true) to 11398.24 (if believed), `processing_fees` from 4353.21 (true) to 4238.33 (if believed), `refunds` from 8596.9 (true) to 8336.85 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 115275.67 (true) to 133378.33 (if believed), `card_sales_from_earlier_orders` from 18102.66 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 552.55 (true) to 372.55 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

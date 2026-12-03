# Solution note: d1031_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 903003.71
- `card_sales_from_month_orders`: 668001.54
- `card_sales_from_earlier_orders`: 452179.89
- `processing_fees`: 33489.42
- `refunds`: 178928.35
- `chargebacks`: 4759.95

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 668001.54 (true) to 679486.77 (if believed), `card_sales_from_earlier_orders` from 452179.89 (true) to 440694.66 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 452179.89 (true) to 289345.62 (if believed), `processing_fees` from 33489.42 (true) to 28619.93 (if believed), `refunds` from 178928.35 (true) to 146720.82 (if believed), `chargebacks` from 4759.95 (true) to 4649.28 (if believed)
- **payout_sent** moves `deposited` from 903003.71 (true) to 631682.7 (if believed), `card_sales_from_earlier_orders` from 452179.89 (true) to 115165.27 (if believed), `processing_fees` from 33489.42 (true) to 23410.38 (if believed), `refunds` from 178928.35 (true) to 124381.28 (if believed), `chargebacks` from 4759.95 (true) to 3692.45 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 668001.54 (true) to 1120181.43 (if believed), `card_sales_from_earlier_orders` from 452179.89 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 4759.95 (true) to 4534.95 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

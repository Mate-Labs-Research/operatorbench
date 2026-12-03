# Solution note: d1033_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 257060.56
- `card_sales_from_month_orders`: 165963.13
- `card_sales_from_earlier_orders`: 109630.98
- `processing_fees`: 9303.49
- `refunds`: 7862.02
- `chargebacks`: 1368.04

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 165963.13 (true) to 168249.05 (if believed), `card_sales_from_earlier_orders` from 109630.98 (true) to 107345.06 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 109630.98 (true) to 57874.63 (if believed), `processing_fees` from 9303.49 (true) to 7558.91 (if believed), `refunds` from 7862.02 (true) to 6157.6 (if believed), `chargebacks` from 1368.04 (true) to 1195.97 (if believed)
- **payout_sent** moves `deposited` from 257060.56 (true) to 308635.39 (if believed), `card_sales_from_month_orders` from 165963.13 (true) to 222495.83 (if believed), `processing_fees` from 9303.49 (true) to 11196.99 (if believed), `refunds` from 7862.02 (true) to 8992.5 (if believed), `chargebacks` from 1368.04 (true) to 3301.93 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 165963.13 (true) to 275594.11 (if believed), `card_sales_from_earlier_orders` from 109630.98 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1368.04 (true) to 1203.04 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

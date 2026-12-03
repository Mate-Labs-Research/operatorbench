# Solution note: d1005_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 431940.04
- `card_sales_from_month_orders`: 422539.22
- `card_sales_from_earlier_orders`: 48925.43
- `processing_fees`: 14650.93
- `refunds`: 23752.06
- `chargebacks`: 1121.62

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 422539.22 (true) to 428552.2 (if believed), `card_sales_from_earlier_orders` from 48925.43 (true) to 42912.45 (if believed)
- **failed_payout** moves `deposited` from 431940.04 (true) to 468360.87 (if believed)
- **payout_sent** moves `deposited` from 431940.04 (true) to 447527.96 (if believed), `card_sales_from_month_orders` from 422539.22 (true) to 450709.32 (if believed), `card_sales_from_earlier_orders` from 48925.43 (true) to 36737.4 (if believed), `processing_fees` from 14650.93 (true) to 15146.82 (if believed), `refunds` from 23752.06 (true) to 23826.22 (if believed), `chargebacks` from 1121.62 (true) to 945.72 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 422539.22 (true) to 471464.65 (if believed), `card_sales_from_earlier_orders` from 48925.43 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1121.62 (true) to 1001.62 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1011_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 85409.34
- `card_sales_from_month_orders`: 94486.18
- `card_sales_from_earlier_orders`: 21629.59
- `processing_fees`: 3918.41
- `refunds`: 24849.82
- `chargebacks`: 1938.2

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 94486.18 (true) to 95913.34 (if believed), `card_sales_from_earlier_orders` from 21629.59 (true) to 20202.43 (if believed)
- **failed_payout** moves `deposited` from 85409.34 (true) to 104415.41 (if believed)
- **payout_sent** moves `deposited` from 85409.34 (true) to 81225.78 (if believed), `card_sales_from_month_orders` from 94486.18 (true) to 101921.5 (if believed), `card_sales_from_earlier_orders` from 21629.59 (true) to 6871.49 (if believed), `processing_fees` from 3918.41 (true) to 3684.07 (if believed), `refunds` from 24849.82 (true) to 21986.04 (if believed), `chargebacks` from 1938.2 (true) to 1897.1 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 94486.18 (true) to 116115.77 (if believed), `card_sales_from_earlier_orders` from 21629.59 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1938.2 (true) to 1638.2 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1022_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 77700.91
- `card_sales_from_month_orders`: 60730.09
- `card_sales_from_earlier_orders`: 21636.27
- `processing_fees`: 2965.53
- `refunds`: 1307.87
- `chargebacks`: 392.05

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 60730.09 (true) to 61933.09 (if believed), `card_sales_from_earlier_orders` from 21636.27 (true) to 20433.27 (if believed)
- **failed_payout** moves `deposited` from 77700.91 (true) to 80540.17 (if believed)
- **payout_sent** moves `deposited` from 77700.91 (true) to 75942.64 (if believed), `card_sales_from_month_orders` from 60730.09 (true) to 62572.94 (if believed), `card_sales_from_earlier_orders` from 21636.27 (true) to 17949.2 (if believed), `processing_fees` from 2965.53 (true) to 2903.29 (if believed), `refunds` from 1307.87 (true) to 1284.16 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 60730.09 (true) to 82366.36 (if believed), `card_sales_from_earlier_orders` from 21636.27 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 392.05 (true) to 287.05 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

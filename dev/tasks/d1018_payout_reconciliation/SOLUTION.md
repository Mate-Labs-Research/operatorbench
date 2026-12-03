# Solution note: d1018_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 277734.94
- `card_sales_from_month_orders`: 271153.17
- `card_sales_from_earlier_orders`: 31777.79
- `processing_fees`: 9144.46
- `refunds`: 15660.0
- `chargebacks`: 391.56

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 271153.17 (true) to 271623.9 (if believed), `card_sales_from_earlier_orders` from 31777.79 (true) to 31307.06 (if believed)
- **payout_sent** moves `deposited` from 277734.94 (true) to 271687.1 (if believed), `card_sales_from_month_orders` from 271153.17 (true) to 277977.74 (if believed), `card_sales_from_earlier_orders` from 31777.79 (true) to 19844.22 (if believed), `processing_fees` from 9144.46 (true) to 8987.63 (if believed), `refunds` from 15660.0 (true) to 16755.67 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 271153.17 (true) to 302930.96 (if believed), `card_sales_from_earlier_orders` from 31777.79 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 391.56 (true) to 331.56 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

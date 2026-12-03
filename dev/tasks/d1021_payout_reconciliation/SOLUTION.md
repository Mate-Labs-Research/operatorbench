# Solution note: d1021_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 150217.31
- `card_sales_from_month_orders`: 134208.21
- `card_sales_from_earlier_orders`: 20824.44
- `processing_fees`: 4368.52
- `refunds`: 100.7
- `chargebacks`: 346.12

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 134208.21 (true) to 135398.14 (if believed), `card_sales_from_earlier_orders` from 20824.44 (true) to 19634.51 (if believed)
- **failed_payout** moves `deposited` from 150217.31 (true) to 155397.23 (if believed)
- **payout_sent** moves `deposited` from 150217.31 (true) to 154637.94 (if believed), `card_sales_from_month_orders` from 134208.21 (true) to 148250.12 (if believed), `card_sales_from_earlier_orders` from 20824.44 (true) to 11337.41 (if believed), `processing_fees` from 4368.52 (true) to 4502.77 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 134208.21 (true) to 155032.65 (if believed), `card_sales_from_earlier_orders` from 20824.44 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 346.12 (true) to 301.12 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

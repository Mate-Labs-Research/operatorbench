# Solution note: d1025_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 167668.24
- `card_sales_from_month_orders`: 147070.7
- `card_sales_from_earlier_orders`: 29278.73
- `processing_fees`: 5915.13
- `refunds`: 2068.73
- `chargebacks`: 697.33

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 147070.7 (true) to 148632.93 (if believed), `card_sales_from_earlier_orders` from 29278.73 (true) to 27716.5 (if believed)
- **failed_payout** moves `deposited` from 167668.24 (true) to 177860.62 (if believed)
- **payout_sent** moves `deposited` from 167668.24 (true) to 156020.06 (if believed), `card_sales_from_month_orders` from 147070.7 (true) to 152571.03 (if believed), `card_sales_from_earlier_orders` from 29278.73 (true) to 11608.32 (if believed), `processing_fees` from 5915.13 (true) to 5515.03 (if believed), `refunds` from 2068.73 (true) to 1946.93 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 147070.7 (true) to 176349.43 (if believed), `card_sales_from_earlier_orders` from 29278.73 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 697.33 (true) to 547.33 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

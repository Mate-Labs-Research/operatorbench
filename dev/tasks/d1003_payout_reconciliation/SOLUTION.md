# Solution note: d1003_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 186601.76
- `card_sales_from_month_orders`: 215139.66
- `card_sales_from_earlier_orders`: 51270.05
- `processing_fees`: 8432.77
- `refunds`: 69880.93
- `chargebacks`: 1494.25

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 215139.66 (true) to 216002.41 (if believed), `card_sales_from_earlier_orders` from 51270.05 (true) to 50407.3 (if believed)
- **failed_payout** moves `deposited` from 186601.76 (true) to 192532.6 (if believed)
- **payout_sent** moves `deposited` from 186601.76 (true) to 175070.06 (if believed), `card_sales_from_month_orders` from 215139.66 (true) to 232562.07 (if believed), `card_sales_from_earlier_orders` from 51270.05 (true) to 18191.26 (if believed), `processing_fees` from 8432.77 (true) to 7942.79 (if believed), `refunds` from 69880.93 (true) to 66471.81 (if believed), `chargebacks` from 1494.25 (true) to 1268.67 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 215139.66 (true) to 266409.71 (if believed), `card_sales_from_earlier_orders` from 51270.05 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1494.25 (true) to 1254.25 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

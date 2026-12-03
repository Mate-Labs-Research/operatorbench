# Solution note: d1008_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 224795.17
- `card_sales_from_month_orders`: 246156.23
- `card_sales_from_earlier_orders`: 72164.71
- `processing_fees`: 9789.49
- `refunds`: 82512.24
- `chargebacks`: 1224.04

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 246156.23 (true) to 248221.55 (if believed), `card_sales_from_earlier_orders` from 72164.71 (true) to 70099.39 (if believed)
- **failed_payout** moves `deposited` from 224795.17 (true) to 247327.71 (if believed)
- **payout_sent** moves `deposited` from 224795.17 (true) to 230619.44 (if believed), `card_sales_from_month_orders` from 246156.23 (true) to 293030.25 (if believed), `card_sales_from_earlier_orders` from 72164.71 (true) to 38270.3 (if believed), `processing_fees` from 9789.49 (true) to 10184.56 (if believed), `refunds` from 82512.24 (true) to 89176.84 (if believed), `chargebacks` from 1224.04 (true) to 1319.71 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 246156.23 (true) to 318320.94 (if believed), `card_sales_from_earlier_orders` from 72164.71 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1224.04 (true) to 1164.04 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

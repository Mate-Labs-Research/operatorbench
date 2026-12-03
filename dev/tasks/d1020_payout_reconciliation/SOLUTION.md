# Solution note: d1020_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 269161.03
- `card_sales_from_month_orders`: 221693.45
- `card_sales_from_earlier_orders`: 64815.35
- `processing_fees`: 8947.29
- `refunds`: 6774.14
- `chargebacks`: 1626.34

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 221693.45 (true) to 226180.87 (if believed), `card_sales_from_earlier_orders` from 64815.35 (true) to 60327.93 (if believed)
- **failed_payout** moves `deposited` from 269161.03 (true) to 339395.22 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 221693.45 (true) to 286508.8 (if believed), `card_sales_from_earlier_orders` from 64815.35 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1626.34 (true) to 1386.34 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

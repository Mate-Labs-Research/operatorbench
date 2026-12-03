# Solution note: d1035_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 2573834.98
- `card_sales_from_month_orders`: 2132471.45
- `card_sales_from_earlier_orders`: 783465.49
- `processing_fees`: 85192.36
- `refunds`: 224723.02
- `chargebacks`: 32186.58

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 2132471.45 (true) to 2166111.91 (if believed), `card_sales_from_earlier_orders` from 783465.49 (true) to 749825.03 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 783465.49 (true) to 704977.88 (if believed), `processing_fees` from 85192.36 (true) to 82899.7 (if believed), `refunds` from 224723.02 (true) to 219934.06 (if believed)
- **payout_sent** moves `deposited` from 2573834.98 (true) to 2512676.57 (if believed), `card_sales_from_month_orders` from 2132471.45 (true) to 2293450.73 (if believed), `card_sales_from_earlier_orders` from 783465.49 (true) to 537854.29 (if believed), `processing_fees` from 85192.36 (true) to 82721.43 (if believed), `refunds` from 224723.02 (true) to 204783.23 (if believed), `chargebacks` from 32186.58 (true) to 31123.79 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 2132471.45 (true) to 2915936.94 (if believed), `card_sales_from_earlier_orders` from 783465.49 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 32186.58 (true) to 31841.58 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

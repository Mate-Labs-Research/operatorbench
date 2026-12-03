# Solution note: d1002_payout_reconciliation

Family: payout_reconciliation (finance). Draw: natural.

## Answer

- `deposited`: 154076.35
- `card_sales_from_month_orders`: 151793.89
- `card_sales_from_earlier_orders`: 16077.96
- `processing_fees`: 5907.66
- `refunds`: 5775.29
- `chargebacks`: 2112.55

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 151793.89 (true) to 152053.65 (if believed), `card_sales_from_earlier_orders` from 16077.96 (true) to 15818.2 (if believed)
- **failed_payout** moves `deposited` from 154076.35 (true) to 165254.38 (if believed), `card_sales_from_earlier_orders` from 16077.96 (true) to 11821.17 (if believed), `processing_fees` from 5907.66 (true) to 5754.68 (if believed), `refunds` from 5775.29 (true) to 5623.77 (if believed), `chargebacks` from 2112.55 (true) to 2081.82 (if believed)
- **payout_sent** moves `deposited` from 154076.35 (true) to 151551.45 (if believed), `card_sales_from_month_orders` from 151793.89 (true) to 156452.25 (if believed), `card_sales_from_earlier_orders` from 16077.96 (true) to 8618.74 (if believed), `processing_fees` from 5907.66 (true) to 5802.73 (if believed), `refunds` from 5775.29 (true) to 5606.2 (if believed), `chargebacks` from 2112.55 (true) to 2110.61 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 151793.89 (true) to 167871.85 (if believed), `card_sales_from_earlier_orders` from 16077.96 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 2112.55 (true) to 1707.55 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

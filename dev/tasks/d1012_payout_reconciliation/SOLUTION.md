# Solution note: d1012_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 606544.83
- `card_sales_from_month_orders`: 359347.13
- `card_sales_from_earlier_orders`: 278446.05
- `processing_fees`: 19696.81
- `refunds`: 10348.78
- `chargebacks`: 1202.76

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 359347.13 (true) to 366036.12 (if believed), `card_sales_from_earlier_orders` from 278446.05 (true) to 271757.06 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 278446.05 (true) to 187514.66 (if believed), `processing_fees` from 19696.81 (true) to 16894.46 (if believed), `refunds` from 10348.78 (true) to 9362.71 (if believed), `chargebacks` from 1202.76 (true) to 893.98 (if believed)
- **payout_sent** moves `deposited` from 606544.83 (true) to 423995.67 (if believed), `card_sales_from_earlier_orders` from 278446.05 (true) to 87234.88 (if believed), `processing_fees` from 19696.81 (true) to 13811.77 (if believed), `refunds` from 10348.78 (true) to 7880.59 (if believed), `chargebacks` from 1202.76 (true) to 893.98 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 359347.13 (true) to 637793.18 (if believed), `card_sales_from_earlier_orders` from 278446.05 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1202.76 (true) to 1082.76 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

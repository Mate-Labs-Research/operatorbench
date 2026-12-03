# Solution note: d1026_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 474090.57
- `card_sales_from_month_orders`: 344467.7
- `card_sales_from_earlier_orders`: 149966.22
- `processing_fees`: 15123.91
- `refunds`: 3341.18
- `chargebacks`: 1878.26

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 344467.7 (true) to 350260.39 (if believed), `card_sales_from_earlier_orders` from 149966.22 (true) to 144173.53 (if believed)
- **payout_sent** moves `deposited` from 474090.57 (true) to 378034.78 (if believed), `card_sales_from_earlier_orders` from 149966.22 (true) to 49999.76 (if believed), `processing_fees` from 15123.91 (true) to 12083.26 (if believed), `refunds` from 3341.18 (true) to 2665.29 (if believed), `chargebacks` from 1878.26 (true) to 1684.13 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 344467.7 (true) to 494433.92 (if believed), `card_sales_from_earlier_orders` from 149966.22 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 1878.26 (true) to 1743.26 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

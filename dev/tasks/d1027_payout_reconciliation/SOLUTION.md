# Solution note: d1027_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 89873.57
- `card_sales_from_month_orders`: 63131.34
- `card_sales_from_earlier_orders`: 37435.28
- `processing_fees`: 2932.13
- `refunds`: 7544.55
- `chargebacks`: 216.37

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 63131.34 (true) to 64156.3 (if believed), `card_sales_from_earlier_orders` from 37435.28 (true) to 36410.32 (if believed)
- **payout_sent** moves `deposited` from 89873.57 (true) to 66416.34 (if believed), `card_sales_from_earlier_orders` from 37435.28 (true) to 11477.57 (if believed), `processing_fees` from 2932.13 (true) to 2170.61 (if believed), `refunds` from 7544.55 (true) to 5805.59 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 63131.34 (true) to 100566.62 (if believed), `card_sales_from_earlier_orders` from 37435.28 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 216.37 (true) to 186.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

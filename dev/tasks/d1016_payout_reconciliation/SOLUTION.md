# Solution note: d1016_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 576205.33
- `card_sales_from_month_orders`: 492031.94
- `card_sales_from_earlier_orders`: 120869.52
- `processing_fees`: 18337.12
- `refunds`: 15351.67
- `chargebacks`: 3007.34

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 492031.94 (true) to 503339.26 (if believed), `card_sales_from_earlier_orders` from 120869.52 (true) to 109562.2 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 120869.52 (true) to 71543.25 (if believed), `processing_fees` from 18337.12 (true) to 16857.46 (if believed), `refunds` from 15351.67 (true) to 14967.8 (if believed)
- **payout_sent** moves `deposited` from 576205.33 (true) to 543324.45 (if believed), `card_sales_from_month_orders` from 492031.94 (true) to 540494.01 (if believed), `card_sales_from_earlier_orders` from 120869.52 (true) to 36982.91 (if believed), `processing_fees` from 18337.12 (true) to 17272.67 (if believed), `refunds` from 15351.67 (true) to 14170.6 (if believed), `chargebacks` from 3007.34 (true) to 2709.2 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 492031.94 (true) to 612901.46 (if believed), `card_sales_from_earlier_orders` from 120869.52 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 3007.34 (true) to 2842.34 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

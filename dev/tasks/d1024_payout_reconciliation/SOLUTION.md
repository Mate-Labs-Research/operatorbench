# Solution note: d1024_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 72606.41
- `card_sales_from_month_orders`: 57105.81
- `card_sales_from_earlier_orders`: 18428.88
- `processing_fees`: 2507.78
- `refunds`: 122.43
- `chargebacks`: 298.07

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 57105.81 (true) to 58083.05 (if believed), `card_sales_from_earlier_orders` from 18428.88 (true) to 17451.64 (if believed)
- **failed_payout** moves `deposited` from 72606.41 (true) to 89490.41 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 57105.81 (true) to 75534.69 (if believed), `card_sales_from_earlier_orders` from 18428.88 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 298.07 (true) to 268.07 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

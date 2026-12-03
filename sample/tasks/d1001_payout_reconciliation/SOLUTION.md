# Solution note: d1001_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 434346.64
- `card_sales_from_month_orders`: 301487.49
- `card_sales_from_earlier_orders`: 164285.92
- `processing_fees`: 14364.58
- `refunds`: 14263.54
- `chargebacks`: 2798.65

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 301487.49 (true) to 305106.76 (if believed), `card_sales_from_earlier_orders` from 164285.92 (true) to 160666.65 (if believed)
- **failed_payout** moves `deposited` from 434346.64 (true) to 517832.98 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 301487.49 (true) to 465773.41 (if believed), `card_sales_from_earlier_orders` from 164285.92 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 2798.65 (true) to 2543.65 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

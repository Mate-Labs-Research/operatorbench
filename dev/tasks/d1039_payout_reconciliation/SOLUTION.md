# Solution note: d1039_payout_reconciliation

Family: payout_reconciliation (finance). Draw: adversarial.

## Answer

- `deposited`: 98430.1
- `card_sales_from_month_orders`: 65490.59
- `card_sales_from_earlier_orders`: 41504.49
- `processing_fees`: 3628.89
- `refunds`: 4460.06
- `chargebacks`: 476.03

## What moves the answer

- **store_time** moves `card_sales_from_month_orders` from 65490.59 (true) to 65672.36 (if believed), `card_sales_from_earlier_orders` from 41504.49 (true) to 41322.72 (if believed)
- **failed_payout** moves `card_sales_from_earlier_orders` from 41504.49 (true) to 24516.17 (if believed), `processing_fees` from 3628.89 (true) to 3051.28 (if believed), `refunds` from 4460.06 (true) to 4191.37 (if believed)
- **payout_month** moves `card_sales_from_month_orders` from 65490.59 (true) to 106995.08 (if believed), `card_sales_from_earlier_orders` from 41504.49 (true) to 0.0 (if believed)
- **dispute_fee** moves `chargebacks` from 476.03 (true) to 386.03 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

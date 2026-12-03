# Solution note: d1009_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 1832
- `collected`: 131898.5
- `refunded_to_payment`: 554.96
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.42
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 1832 (true) to 1837 (if believed), `collected` from 131898.5 (true) to 132513.39 (if believed)
- **paid_status** moves `paid_orders` from 1832 (true) to 1871 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

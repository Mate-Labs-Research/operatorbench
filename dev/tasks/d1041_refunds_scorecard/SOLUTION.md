# Solution note: d1041_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 11074
- `collected`: 754395.25
- `refunded_to_payment`: 10076.52
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.34
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 11074 (true) to 11070 (if believed), `collected` from 754395.25 (true) to 753874.7 (if believed)
- **cancel_refund** moves `paid_orders` from 11074 (true) to 11075 (if believed), `collected` from 754395.25 (true) to 754423.38 (if believed), `refunded_to_payment` from 10076.52 (true) to 10104.65 (if believed)
  Orders in this store that carry it (first 2): STU7648, STU21270
- **no_feed** moves `paid_orders` from 11074 (true) to 11050 (if believed), `collected` from 754395.25 (true) to 752874.9 (if believed), `refunded_to_payment` from 10076.52 (true) to 8694.82 (if believed), `refund_rate_pct` from 1.34 (true) to 1.15 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `paid_orders` from 11074 (true) to 11186 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

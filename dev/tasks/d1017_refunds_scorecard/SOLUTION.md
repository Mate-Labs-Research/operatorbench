# Solution note: d1017_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 9657
- `collected`: 6844291.18
- `refunded_to_payment`: 172809.82
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 2.52
- `store_credit_share_pct`: 0.0

## What moves the answer

- **failed_refund** moves `refunded_to_payment` from 172809.82 (true) to 178644.17 (if believed), `refund_rate_pct` from 2.52 (true) to 2.61 (if believed)
  Orders in this store that carry it (first 12): AC-3875, AC-4091, AC-5819, AC-7225, AC-10038, AC-11239, AC-12785, AC-15706, AC-15714, AC-16216, AC-17839, AC-19553
- **store_time** moves `paid_orders` from 9657 (true) to 9650 (if believed), `collected` from 6844291.18 (true) to 6837977.29 (if believed), `refunded_to_payment` from 172809.82 (true) to 173065.29 (if believed), `refund_rate_pct` from 2.52 (true) to 2.53 (if believed)
- **cancel_refund** moves `paid_orders` from 9657 (true) to 9659 (if believed), `collected` from 6844291.18 (true) to 6844568.2 (if believed), `refunded_to_payment` from 172809.82 (true) to 173086.84 (if believed), `refund_rate_pct` from 2.52 (true) to 2.53 (if believed)
  Orders in this store that carry it (first 8): AC-8029, AC-8813, AC-11632, AC-15310, AC-21542, AC-22920, AC-27639, AC-28033
- **shop_cash** moves `refunded_to_payment` from 172809.82 (true) to 172804.89 (if believed), `store_credit_issued` from 0.0 (true) to 4.93 (if believed)
  Orders in this store that carry it (first 2): AC-7436, AC-16012
- **no_feed** moves `paid_orders` from 9657 (true) to 9444 (if believed), `collected` from 6844291.18 (true) to 6745964.91 (if believed), `refunded_to_payment` from 172809.82 (true) to 106253.75 (if believed), `refund_rate_pct` from 2.52 (true) to 1.58 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `paid_orders` from 9657 (true) to 9883 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

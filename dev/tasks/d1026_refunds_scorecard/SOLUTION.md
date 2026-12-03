# Solution note: d1026_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2375
- `collected`: 504265.34
- `refunded_to_payment`: 1756.91
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.35
- `store_credit_share_pct`: 0.0

## What moves the answer

- **typed_payment** moves `paid_orders` from 2375 (true) to 2376 (if believed), `collected` from 504265.34 (true) to 504480.75 (if believed)
  Orders in this store that carry it (first 5): MS-8026, MS-12778, MS-15043, MS-17296, MS-18991
- **store_time** moves `paid_orders` from 2375 (true) to 2371 (if believed), `collected` from 504265.34 (true) to 505610.53 (if believed)
- **paid_status** moves `paid_orders` from 2375 (true) to 2392 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

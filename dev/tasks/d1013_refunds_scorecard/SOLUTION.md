# Solution note: d1013_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 2146
- `collected`: 413791.06
- `refunded_to_payment`: 28505.81
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 6.89
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 2146 (true) to 2149 (if believed), `collected` from 413791.06 (true) to 414299.82 (if believed), `refunded_to_payment` from 28505.81 (true) to 28636.49 (if believed), `refund_rate_pct` from 6.89 (true) to 6.91 (if believed)
- **no_feed** moves `paid_orders` from 2146 (true) to 2144 (if believed), `collected` from 413791.06 (true) to 413388.18 (if believed), `refunded_to_payment` from 28505.81 (true) to 28102.93 (if believed), `refund_rate_pct` from 6.89 (true) to 6.8 (if believed)
  Orders in this store that carry it (first 12): #3768, #3992, #4182, #4421, #4553, #4572, #4717, #4751, #4764, #4964, #4973, #5023
- **paid_status** moves `paid_orders` from 2146 (true) to 2157 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

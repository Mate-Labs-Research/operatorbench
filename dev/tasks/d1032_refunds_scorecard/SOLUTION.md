# Solution note: d1032_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2477
- `collected`: 257830.3
- `refunded_to_payment`: 2997.35
- `store_credit_issued`: 496.25
- `refund_rate_pct`: 1.35
- `store_credit_share_pct`: 14.2

## What moves the answer

- **imported** moves `paid_orders` from 2477 (true) to 2476 (if believed), `collected` from 257830.3 (true) to 257786.4 (if believed), `refund_rate_pct` from 1.35 (true) to 1.36 (if believed)
  Orders in this store that carry it (first 12): #2313, #2365, #3073, #3614, #3736, #3809, #3868, #4036, #4159, #4169, #4354, #4603
- **store_time** moves `paid_orders` from 2477 (true) to 2481 (if believed), `collected` from 257830.3 (true) to 258255.32 (if believed), `refunded_to_payment` from 2997.35 (true) to 3027.35 (if believed), `store_credit_issued` from 496.25 (true) to 600.5 (if believed), `refund_rate_pct` from 1.35 (true) to 1.4 (if believed), `store_credit_share_pct` from 14.2 (true) to 16.55 (if believed)
- **cancel_refund** moves `paid_orders` from 2477 (true) to 2478 (if believed), `collected` from 257830.3 (true) to 257892.4 (if believed), `refunded_to_payment` from 2997.35 (true) to 3059.45 (if believed), `refund_rate_pct` from 1.35 (true) to 1.38 (if believed), `store_credit_share_pct` from 14.2 (true) to 13.96 (if believed)
  Orders in this store that carry it (first 5): #4205, #8291, #11089, #22181, #23980
- **no_feed** moves `paid_orders` from 2477 (true) to 2474 (if believed), `collected` from 257830.3 (true) to 257689.01 (if believed), `refunded_to_payment` from 2997.35 (true) to 2908.85 (if believed), `store_credit_issued` from 496.25 (true) to 443.46 (if believed), `refund_rate_pct` from 1.35 (true) to 1.3 (if believed), `store_credit_share_pct` from 14.2 (true) to 13.23 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

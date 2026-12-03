# Solution note: d1024_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 2466
- `collected`: 258169.54
- `refunded_to_payment`: 2530.3
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.98
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 2466 (true) to 2458 (if believed), `collected` from 258169.54 (true) to 256714.76 (if believed), `refund_rate_pct` from 0.98 (true) to 0.99 (if believed)
- **no_feed** moves `paid_orders` from 2466 (true) to 2464 (if believed), `collected` from 258169.54 (true) to 258059.83 (if believed), `refunded_to_payment` from 2530.3 (true) to 2465.49 (if believed), `refund_rate_pct` from 0.98 (true) to 0.96 (if believed)
  Orders in this store that carry it (first 12): #4196, #4212, #4215, #4220, #4226, #4227, #4240, #4244, #4250, #4265, #4266, #4267
- **paid_status** moves `paid_orders` from 2466 (true) to 2516 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

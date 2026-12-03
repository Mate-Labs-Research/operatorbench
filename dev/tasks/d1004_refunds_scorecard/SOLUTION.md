# Solution note: d1004_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 9475
- `collected`: 408210.54
- `refunded_to_payment`: 2377.83
- `store_credit_issued`: 559.96
- `refund_rate_pct`: 0.72
- `store_credit_share_pct`: 19.06

## What moves the answer

- **store_time** moves `paid_orders` from 9475 (true) to 9476 (if believed), `collected` from 408210.54 (true) to 408278.45 (if believed), `refunded_to_payment` from 2377.83 (true) to 2369.57 (if believed), `store_credit_share_pct` from 19.06 (true) to 19.11 (if believed)
- **cancel_refund** moves `paid_orders` from 9475 (true) to 9503 (if believed), `collected` from 408210.54 (true) to 409472.91 (if believed), `refunded_to_payment` from 2377.83 (true) to 3603.72 (if believed), `refund_rate_pct` from 0.72 (true) to 1.02 (if believed), `store_credit_share_pct` from 19.06 (true) to 13.45 (if believed)
  Orders in this store that carry it (first 12): #4949, #4959, #4987, #5009, #5634, #6240, #6369, #6414, #6725, #7438, #7671, #7753
- **no_feed** moves `paid_orders` from 9475 (true) to 9459 (if believed), `collected` from 408210.54 (true) to 407616.59 (if believed), `refunded_to_payment` from 2377.83 (true) to 2236.37 (if believed), `store_credit_issued` from 559.96 (true) to 332.16 (if believed), `refund_rate_pct` from 0.72 (true) to 0.63 (if believed), `store_credit_share_pct` from 19.06 (true) to 12.93 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `paid_orders` from 9475 (true) to 9583 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

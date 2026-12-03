# Solution note: d1030_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 2470
- `collected`: 1133462.94
- `refunded_to_payment`: 4964.42
- `store_credit_issued`: 1841.37
- `refund_rate_pct`: 0.6
- `store_credit_share_pct`: 27.06

## What moves the answer

- **store_time** moves `paid_orders` from 2470 (true) to 2469 (if believed), `collected` from 1133462.94 (true) to 1131467.19 (if believed)
- **cancel_refund** moves `paid_orders` from 2470 (true) to 2471 (if believed), `collected` from 1133462.94 (true) to 1133778.21 (if believed), `refunded_to_payment` from 4964.42 (true) to 5279.69 (if believed), `refund_rate_pct` from 0.6 (true) to 0.63 (if believed), `store_credit_share_pct` from 27.06 (true) to 25.86 (if believed)
  Orders in this store that carry it (first 12): #4523, #4845, #5607, #5874, #8918, #9404, #10316, #11103, #12142, #12367, #14648, #21879
- **no_feed** moves `paid_orders` from 2470 (true) to 2450 (if believed), `collected` from 1133462.94 (true) to 1127368.01 (if believed), `refunded_to_payment` from 4964.42 (true) to 1394.27 (if believed), `store_credit_issued` from 1841.37 (true) to 1757.26 (if believed), `refund_rate_pct` from 0.6 (true) to 0.28 (if believed), `store_credit_share_pct` from 27.06 (true) to 55.76 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `paid_orders` from 2470 (true) to 2645 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

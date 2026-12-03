# Solution note: d1015_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2373
- `collected`: 174727.22
- `refunded_to_payment`: 14442.21
- `store_credit_issued`: 1555.59
- `refund_rate_pct`: 9.16
- `store_credit_share_pct`: 9.72

## What moves the answer

- **store_time** moves `paid_orders` from 2373 (true) to 2376 (if believed), `collected` from 174727.22 (true) to 173935.26 (if believed), `refunded_to_payment` from 14442.21 (true) to 14405.64 (if believed), `refund_rate_pct` from 9.16 (true) to 9.18 (if believed), `store_credit_share_pct` from 9.72 (true) to 9.75 (if believed)
- **cancel_refund** moves `paid_orders` from 2373 (true) to 2382 (if believed), `collected` from 174727.22 (true) to 175368.07 (if believed), `refunded_to_payment` from 14442.21 (true) to 15057.32 (if believed), `refund_rate_pct` from 9.16 (true) to 9.47 (if believed), `store_credit_share_pct` from 9.72 (true) to 9.36 (if believed)
  Orders in this store that carry it (first 12): #5739, #6031, #6708, #7560, #7649, #7783, #8137, #8456, #9389, #9758, #9796, #10066
- **no_feed** moves `paid_orders` from 2373 (true) to 2070 (if believed), `collected` from 174727.22 (true) to 160117.08 (if believed), `refunded_to_payment` from 14442.21 (true) to 4661.9 (if believed), `store_credit_issued` from 1555.59 (true) to 315.44 (if believed), `refund_rate_pct` from 9.16 (true) to 3.11 (if believed), `store_credit_share_pct` from 9.72 (true) to 6.34 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `paid_orders` from 2373 (true) to 2379 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

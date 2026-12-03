# Solution note: d1037_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 2750
- `collected`: 517045.59
- `refunded_to_payment`: 20922.07
- `store_credit_issued`: 2681.99
- `refund_rate_pct`: 4.57
- `store_credit_share_pct`: 11.36

## What moves the answer

- **store_time** moves `paid_orders` from 2750 (true) to 2741 (if believed), `collected` from 517045.59 (true) to 512323.77 (if believed), `refunded_to_payment` from 20922.07 (true) to 20472.37 (if believed), `store_credit_issued` from 2681.99 (true) to 2516.72 (if believed), `refund_rate_pct` from 4.57 (true) to 4.49 (if believed), `store_credit_share_pct` from 11.36 (true) to 10.95 (if believed)
- **cancel_refund** moves `paid_orders` from 2750 (true) to 2752 (if believed), `collected` from 517045.59 (true) to 517468.41 (if believed), `refunded_to_payment` from 20922.07 (true) to 21344.89 (if believed), `refund_rate_pct` from 4.57 (true) to 4.64 (if believed), `store_credit_share_pct` from 11.36 (true) to 11.16 (if believed)
  Orders in this store that carry it (first 12): WS-5921, WS-6321, WS-6612, WS-9829, WS-9865, WS-10031, WS-11795, WS-12189, WS-12434, WS-13858, WS-13898, WS-15306
- **no_feed** moves `paid_orders` from 2750 (true) to 2746 (if believed), `collected` from 517045.59 (true) to 516673.54 (if believed), `refunded_to_payment` from 20922.07 (true) to 20748.85 (if believed), `refund_rate_pct` from 4.57 (true) to 4.53 (if believed), `store_credit_share_pct` from 11.36 (true) to 11.45 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `paid_orders` from 2750 (true) to 2853 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

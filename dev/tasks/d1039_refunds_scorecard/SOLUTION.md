# Solution note: d1039_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 3401
- `collected`: 226462.68
- `refunded_to_payment`: 9850.84
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 4.35
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 3401 (true) to 3407 (if believed), `collected` from 226462.68 (true) to 226650.45 (if believed), `refunded_to_payment` from 9850.84 (true) to 9823.37 (if believed), `refund_rate_pct` from 4.35 (true) to 4.33 (if believed)
- **cancel_refund** moves `paid_orders` from 3401 (true) to 3402 (if believed), `collected` from 226462.68 (true) to 226488.74 (if believed), `refunded_to_payment` from 9850.84 (true) to 9876.9 (if believed), `refund_rate_pct` from 4.35 (true) to 4.36 (if believed)
  Orders in this store that carry it (first 5): #7441, #18885, #26125, #27007, #28207
- **shop_cash** moves `refunded_to_payment` from 9850.84 (true) to 9836.3 (if believed), `store_credit_issued` from 0.0 (true) to 14.54 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.15 (if believed)
  Orders in this store that carry it (first 3): #10278, #15183, #16800
- **no_feed** moves `paid_orders` from 3401 (true) to 3400 (if believed), `collected` from 226462.68 (true) to 226429.42 (if believed), `refunded_to_payment` from 9850.84 (true) to 9817.58 (if believed), `refund_rate_pct` from 4.35 (true) to 4.34 (if believed)
  Orders in this store that carry it (first 12): #7056, #7073, #7093, #7273, #7402, #7445, #7451, #7458, #7508, #7577, #7591, #7643
- **paid_status** moves `paid_orders` from 3401 (true) to 3537 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

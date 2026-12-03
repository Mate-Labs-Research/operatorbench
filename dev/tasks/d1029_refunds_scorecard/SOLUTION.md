# Solution note: d1029_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 1461
- `collected`: 169082.68
- `refunded_to_payment`: 14156.68
- `store_credit_issued`: 849.35
- `refund_rate_pct`: 8.87
- `store_credit_share_pct`: 5.66

## What moves the answer

- **store_time** moves `paid_orders` from 1461 (true) to 1460 (if believed), `collected` from 169082.68 (true) to 168510.63 (if believed), `refunded_to_payment` from 14156.68 (true) to 14118.19 (if believed), `refund_rate_pct` from 8.87 (true) to 8.88 (if believed), `store_credit_share_pct` from 5.66 (true) to 5.67 (if believed)
- **no_feed** moves `paid_orders` from 1461 (true) to 1444 (if believed), `collected` from 169082.68 (true) to 168177.76 (if believed), `refunded_to_payment` from 14156.68 (true) to 13364.75 (if believed), `store_credit_issued` from 849.35 (true) to 826.11 (if believed), `refund_rate_pct` from 8.87 (true) to 8.44 (if believed), `store_credit_share_pct` from 5.66 (true) to 5.82 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `paid_orders` from 1461 (true) to 1498 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

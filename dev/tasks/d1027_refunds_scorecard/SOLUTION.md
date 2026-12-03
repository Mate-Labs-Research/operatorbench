# Solution note: d1027_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 794
- `collected`: 91883.53
- `refunded_to_payment`: 3546.78
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 3.86
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 794 (true) to 793 (if believed), `collected` from 91883.53 (true) to 91554.58 (if believed), `refunded_to_payment` from 3546.78 (true) to 3529.99 (if believed)
- **cancel_refund** moves `paid_orders` from 794 (true) to 795 (if believed), `collected` from 91883.53 (true) to 92180.47 (if believed), `refunded_to_payment` from 3546.78 (true) to 3843.72 (if believed), `refund_rate_pct` from 3.86 (true) to 4.17 (if believed)
  Orders in this store that carry it (first 1): #2961
- **no_feed** moves `paid_orders` from 794 (true) to 787 (if believed), `collected` from 91883.53 (true) to 91560.56 (if believed), `refunded_to_payment` from 3546.78 (true) to 3314.78 (if believed), `refund_rate_pct` from 3.86 (true) to 3.62 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `paid_orders` from 794 (true) to 810 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1002_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8883
- `collected`: 476401.87
- `refunded_to_payment`: 6568.5
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.38
- `store_credit_share_pct`: 0.0

## What moves the answer

- **failed_refund** moves `refunded_to_payment` from 6568.5 (true) to 6578.4 (if believed)
  Orders in this store that carry it (first 3): #10746, #18163, #23349
- **store_time** moves `paid_orders` from 8883 (true) to 8887 (if believed), `collected` from 476401.87 (true) to 476488.48 (if believed), `refunded_to_payment` from 6568.5 (true) to 6559.14 (if believed)
- **cancel_refund** moves `paid_orders` from 8883 (true) to 8902 (if believed), `collected` from 476401.87 (true) to 477447.15 (if believed), `refunded_to_payment` from 6568.5 (true) to 7604.46 (if believed), `refund_rate_pct` from 1.38 (true) to 1.59 (if believed)
  Orders in this store that carry it (first 12): #7229, #7909, #8374, #8435, #9199, #9436, #9889, #10091, #10234, #10808, #10948, #11165
- **shop_cash** moves `refunded_to_payment` from 6568.5 (true) to 6566.74 (if believed), `store_credit_issued` from 0.0 (true) to 1.76 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.03 (if believed)
  Orders in this store that carry it (first 3): #8161, #9436, #12687
- **no_feed** moves `paid_orders` from 8883 (true) to 8882 (if believed), `collected` from 476401.87 (true) to 476377.18 (if believed), `refunded_to_payment` from 6568.5 (true) to 6547.8 (if believed), `refund_rate_pct` from 1.38 (true) to 1.37 (if believed)
  Orders in this store that carry it (first 12): #6882, #6891, #7003, #7049, #7052, #7078, #7119, #7125, #7184, #7194, #7309, #7498
- **paid_status** moves `paid_orders` from 8883 (true) to 9746 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

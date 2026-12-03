# Solution note: d1016_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 6885
- `collected`: 2146649.67
- `refunded_to_payment`: 31105.78
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.45
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 6885 (true) to 6872 (if believed), `collected` from 2146649.67 (true) to 2148670.01 (if believed)
- **cancel_refund** moves `paid_orders` from 6885 (true) to 6895 (if believed), `collected` from 2146649.67 (true) to 2148935.86 (if believed), `refunded_to_payment` from 31105.78 (true) to 33391.97 (if believed), `refund_rate_pct` from 1.45 (true) to 1.55 (if believed)
  Orders in this store that carry it (first 12): #1958, #2647, #4367, #5397, #6367, #7529, #8035, #9193, #9405, #9952, #11361, #11566
- **no_feed** moves `paid_orders` from 6885 (true) to 6844 (if believed), `collected` from 2146649.67 (true) to 2134352.38 (if believed), `refunded_to_payment` from 31105.78 (true) to 18915.33 (if believed), `refund_rate_pct` from 1.45 (true) to 0.89 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `paid_orders` from 6885 (true) to 7895 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

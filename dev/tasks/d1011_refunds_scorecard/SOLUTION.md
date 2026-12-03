# Solution note: d1011_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 7979
- `collected`: 586374.12
- `refunded_to_payment`: 102304.74
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 17.45
- `store_credit_share_pct`: 0.0

## What moves the answer

- **imported** moves `paid_orders` from 7979 (true) to 7978 (if believed), `collected` from 586374.12 (true) to 586302.24 (if believed)
  Orders in this store that carry it (first 12): #2593, #5867, #6112, #6963, #7551, #7579, #8638, #9751, #11858, #12828, #14581, #14847
- **store_time** moves `paid_orders` from 7979 (true) to 7963 (if believed), `collected` from 586374.12 (true) to 585184.72 (if believed), `refunded_to_payment` from 102304.74 (true) to 102282.73 (if believed), `refund_rate_pct` from 17.45 (true) to 17.48 (if believed)
- **cancel_refund** moves `paid_orders` from 7979 (true) to 7994 (if believed), `collected` from 586374.12 (true) to 587430.94 (if believed), `refunded_to_payment` from 102304.74 (true) to 103345.15 (if believed), `refund_rate_pct` from 17.45 (true) to 17.59 (if believed)
  Orders in this store that carry it (first 12): #1610, #1728, #2002, #2188, #2594, #3003, #3146, #3429, #3699, #4060, #4399, #5360
- **shop_cash** moves `refunded_to_payment` from 102304.74 (true) to 102257.14 (if believed), `store_credit_issued` from 0.0 (true) to 47.6 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.05 (if believed)
  Orders in this store that carry it (first 7): #5106, #5416, #5968, #8523, #9720, #10755, #14064
- **no_feed** moves `paid_orders` from 7979 (true) to 7906 (if believed), `collected` from 586374.12 (true) to 581254.31 (if believed), `refunded_to_payment` from 102304.74 (true) to 98084.94 (if believed), `refund_rate_pct` from 17.45 (true) to 16.87 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `paid_orders` from 7979 (true) to 8855 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

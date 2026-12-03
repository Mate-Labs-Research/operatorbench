# Solution note: d1019_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 864
- `collected`: 184264.9
- `refunded_to_payment`: 1294.22
- `store_credit_issued`: 32.09
- `refund_rate_pct`: 0.72
- `store_credit_share_pct`: 2.42

## What moves the answer

- **store_time** moves `paid_orders` from 864 (true) to 863 (if believed), `collected` from 184264.9 (true) to 183980.27 (if believed), `refunded_to_payment` from 1294.22 (true) to 1148.98 (if believed), `refund_rate_pct` from 0.72 (true) to 0.64 (if believed), `store_credit_share_pct` from 2.42 (true) to 2.72 (if believed)
- **cancel_refund** moves `paid_orders` from 864 (true) to 870 (if believed), `collected` from 184264.9 (true) to 187083.77 (if believed), `refunded_to_payment` from 1294.22 (true) to 4113.09 (if believed), `refund_rate_pct` from 0.72 (true) to 2.22 (if believed), `store_credit_share_pct` from 2.42 (true) to 0.77 (if believed)
  Orders in this store that carry it (first 12): #1626, #1835, #1973, #2224, #2317, #2469, #2667, #2698, #2707, #2924, #3114, #3150
- **paid_status** moves `paid_orders` from 864 (true) to 1014 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

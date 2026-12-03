# Solution note: d1036_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 9103
- `collected`: 1245717.06
- `refunded_to_payment`: 18963.52
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.52
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 9103 (true) to 9098 (if believed), `collected` from 1245717.06 (true) to 1244528.17 (if believed), `refunded_to_payment` from 18963.52 (true) to 19547.31 (if believed), `refund_rate_pct` from 1.52 (true) to 1.57 (if believed)
- **test_flag** moves `paid_orders` from 9103 (true) to 9105 (if believed), `collected` from 1245717.06 (true) to 1246052.56 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4454, CC5401, CC5552, CC5631, CC5912, CC5993, CC6242, CC6616, CC6641, CC7663
- **shop_cash** moves `refunded_to_payment` from 18963.52 (true) to 18416.54 (if believed), `store_credit_issued` from 0.0 (true) to 546.98 (if believed), `store_credit_share_pct` from 0.0 (true) to 2.88 (if believed)
  Orders in this store that carry it (first 6): CC4244, CC6031, CC9442, CC10071, CC12879, CC17978
- **no_feed** moves `paid_orders` from 9103 (true) to 9101 (if believed), `collected` from 1245717.06 (true) to 1245525.63 (if believed), `refunded_to_payment` from 18963.52 (true) to 18777.12 (if believed), `refund_rate_pct` from 1.52 (true) to 1.51 (if believed)
  Orders in this store that carry it (first 12): CC3692, CC3810, CC4144, CC4171, CC4460, CC4474, CC4496, CC4506, CC4693, CC4717, CC4883, CC5063
- **paid_status** moves `paid_orders` from 9103 (true) to 9146 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4476, CC5142, CC5448, CC5912, CC6048, CC6051, CC6924, CC7233, CC7424, CC7497

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1010_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8061
- `collected`: 672558.63
- `refunded_to_payment`: 2758.95
- `store_credit_issued`: 1086.27
- `refund_rate_pct`: 0.57
- `store_credit_share_pct`: 28.25

## What moves the answer

- **store_time** moves `paid_orders` from 8061 (true) to 8054 (if believed), `collected` from 672558.63 (true) to 672668.48 (if believed), `refunded_to_payment` from 2758.95 (true) to 2810.43 (if believed), `store_credit_issued` from 1086.27 (true) to 1053.72 (if believed), `store_credit_share_pct` from 28.25 (true) to 27.27 (if believed)
- **cancel_refund** moves `paid_orders` from 8061 (true) to 8067 (if believed), `collected` from 672558.63 (true) to 673250.42 (if believed), `refunded_to_payment` from 2758.95 (true) to 3443.36 (if believed), `refund_rate_pct` from 0.57 (true) to 0.67 (if believed), `store_credit_share_pct` from 28.25 (true) to 23.98 (if believed)
  Orders in this store that carry it (first 12): JUN7523, JUN8079, JUN8965, JUN9789, JUN10718, JUN11155, JUN12081, JUN15060, JUN17802, JUN17960, JUN18300, JUN19404
- **no_feed** moves `paid_orders` from 8061 (true) to 8004 (if believed), `collected` from 672558.63 (true) to 669714.07 (if believed), `refunded_to_payment` from 2758.95 (true) to 1604.04 (if believed), `store_credit_issued` from 1086.27 (true) to 575.09 (if believed), `refund_rate_pct` from 0.57 (true) to 0.33 (if believed), `store_credit_share_pct` from 28.25 (true) to 26.39 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `paid_orders` from 8061 (true) to 8312 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

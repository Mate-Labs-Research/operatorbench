# Solution note: d1021_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8193
- `collected`: 805414.62
- `refunded_to_payment`: 1785.27
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.22
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 8193 (true) to 8179 (if believed), `collected` from 805414.62 (true) to 803506.86 (if believed)
- **cancel_refund** moves `paid_orders` from 8193 (true) to 8195 (if believed), `collected` from 805414.62 (true) to 805681.66 (if believed), `refunded_to_payment` from 1785.27 (true) to 2052.31 (if believed), `refund_rate_pct` from 0.22 (true) to 0.25 (if believed)
  Orders in this store that carry it (first 2): #14191, #18217
- **no_feed** moves `paid_orders` from 8193 (true) to 8191 (if believed), `collected` from 805414.62 (true) to 805304.99 (if believed), `refunded_to_payment` from 1785.27 (true) to 1725.76 (if believed), `refund_rate_pct` from 0.22 (true) to 0.21 (if believed)
  Orders in this store that carry it (first 12): #6138, #6196, #6199, #6203, #6208, #6229, #6230, #6306, #6307, #6325, #6341, #6345
- **paid_status** moves `paid_orders` from 8193 (true) to 8932 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

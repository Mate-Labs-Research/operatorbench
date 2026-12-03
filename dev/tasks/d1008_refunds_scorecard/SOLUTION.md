# Solution note: d1008_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2154
- `collected`: 395247.39
- `refunded_to_payment`: 84790.91
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 21.45
- `store_credit_share_pct`: 0.0

## What moves the answer

- **imported** moves `collected` from 395247.39 (true) to 395013.22 (if believed), `refunded_to_payment` from 84790.91 (true) to 84891.67 (if believed), `refund_rate_pct` from 21.45 (true) to 21.49 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `paid_orders` from 2154 (true) to 2149 (if believed), `collected` from 395247.39 (true) to 393265.7 (if believed), `refunded_to_payment` from 84790.91 (true) to 85130.27 (if believed), `refund_rate_pct` from 21.45 (true) to 21.65 (if believed)
- **cancel_refund** moves `paid_orders` from 2154 (true) to 2157 (if believed), `collected` from 395247.39 (true) to 395580.01 (if believed), `refunded_to_payment` from 84790.91 (true) to 85123.53 (if believed), `refund_rate_pct` from 21.45 (true) to 21.52 (if believed)
  Orders in this store that carry it (first 12): #9228, #11691, #13216, #14169, #14807, #14916, #15459, #17035, #20338, #22297, #22885, #27875
- **no_feed** moves `paid_orders` from 2154 (true) to 2152 (if believed), `collected` from 395247.39 (true) to 394672.94 (if believed), `refunded_to_payment` from 84790.91 (true) to 84216.46 (if believed), `refund_rate_pct` from 21.45 (true) to 21.34 (if believed)
  Orders in this store that carry it (first 12): #9598, #9615, #9685, #9804, #10036, #10574, #10806, #10953, #12169, #12733, #12870, #13019
- **paid_status** moves `paid_orders` from 2154 (true) to 2182 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

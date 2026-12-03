# Solution note: d1028_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8276
- `collected`: 1138019.61
- `refunded_to_payment`: 24220.24
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 2.13
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 8276 (true) to 8271 (if believed), `collected` from 1138019.61 (true) to 1137194.41 (if believed), `refunded_to_payment` from 24220.24 (true) to 24425.46 (if believed), `refund_rate_pct` from 2.13 (true) to 2.15 (if believed)
- **cancel_refund** moves `paid_orders` from 8276 (true) to 8295 (if believed), `collected` from 1138019.61 (true) to 1141547.22 (if believed), `refunded_to_payment` from 24220.24 (true) to 27747.85 (if believed), `refund_rate_pct` from 2.13 (true) to 2.43 (if believed)
  Orders in this store that carry it (first 12): #PW3581, #PW3786, #PW4514, #PW4988, #PW5121, #PW5157, #PW6527, #PW6640, #PW7408, #PW7587, #PW8023, #PW8774
- **no_feed** moves `paid_orders` from 8276 (true) to 8266 (if believed), `collected` from 1138019.61 (true) to 1137356.4 (if believed), `refunded_to_payment` from 24220.24 (true) to 23588.04 (if believed), `refund_rate_pct` from 2.13 (true) to 2.07 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596
- **paid_status** moves `paid_orders` from 8276 (true) to 8289 (if believed)
  Orders in this store that carry it (first 12): #PW3331, #PW3549, #PW4151, #PW4229, #PW5802, #PW6001, #PW6366, #PW7482, #PW7522, #PW8872, #PW9445, #PW9864

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

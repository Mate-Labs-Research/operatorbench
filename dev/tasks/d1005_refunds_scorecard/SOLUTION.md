# Solution note: d1005_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2901
- `collected`: 400391.48
- `refunded_to_payment`: 12613.42
- `store_credit_issued`: 5715.65
- `refund_rate_pct`: 4.58
- `store_credit_share_pct`: 31.18

## What moves the answer

- **store_time** moves `paid_orders` from 2901 (true) to 2894 (if believed), `collected` from 400391.48 (true) to 398938.77 (if believed), `refunded_to_payment` from 12613.42 (true) to 12558.38 (if believed), `store_credit_issued` from 5715.65 (true) to 5708.66 (if believed), `store_credit_share_pct` from 31.18 (true) to 31.25 (if believed)
- **cancel_refund** moves `paid_orders` from 2901 (true) to 2910 (if believed), `collected` from 400391.48 (true) to 401922.28 (if believed), `refunded_to_payment` from 12613.42 (true) to 14144.22 (if believed), `refund_rate_pct` from 4.58 (true) to 4.94 (if believed), `store_credit_share_pct` from 31.18 (true) to 28.78 (if believed)
  Orders in this store that carry it (first 12): #4678, #5396, #6225, #6609, #6775, #7009, #7679, #8418, #8587, #8672, #8691, #8753
- **no_feed** moves `paid_orders` from 2901 (true) to 2879 (if believed), `collected` from 400391.48 (true) to 398615.67 (if believed), `refunded_to_payment` from 12613.42 (true) to 11478.66 (if believed), `store_credit_issued` from 5715.65 (true) to 5331.61 (if believed), `refund_rate_pct` from 4.58 (true) to 4.22 (if believed), `store_credit_share_pct` from 31.18 (true) to 31.72 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `paid_orders` from 2901 (true) to 2990 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

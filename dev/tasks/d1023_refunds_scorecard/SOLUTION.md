# Solution note: d1023_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 3398
- `collected`: 293370.32
- `refunded_to_payment`: 14307.89
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 4.88
- `store_credit_share_pct`: 0.0

## What moves the answer

- **imported** moves `collected` from 293370.32 (true) to 293311.28 (if believed)
  Orders in this store that carry it (first 12): #5695, #5696, #5697, #5698, #5699, #5700, #5701, #5702, #5703, #5704, #5705, #5706
- **store_time** moves `paid_orders` from 3398 (true) to 3397 (if believed), `collected` from 293370.32 (true) to 293436.21 (if believed), `refunded_to_payment` from 14307.89 (true) to 14050.97 (if believed), `refund_rate_pct` from 4.88 (true) to 4.79 (if believed)
- **cancel_refund** moves `paid_orders` from 3398 (true) to 3401 (if believed), `collected` from 293370.32 (true) to 293587.42 (if believed), `refunded_to_payment` from 14307.89 (true) to 14524.99 (if believed), `refund_rate_pct` from 4.88 (true) to 4.95 (if believed)
  Orders in this store that carry it (first 8): #9361, #10670, #12516, #12569, #14828, #18291, #19205, #19987
- **shop_cash** moves `refunded_to_payment` from 14307.89 (true) to 14297.08 (if believed), `store_credit_issued` from 0.0 (true) to 10.81 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.08 (if believed)
  Orders in this store that carry it (first 6): #8511, #11485, #12233, #14767, #19060, #26592
- **paid_status** moves `paid_orders` from 3398 (true) to 3407 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

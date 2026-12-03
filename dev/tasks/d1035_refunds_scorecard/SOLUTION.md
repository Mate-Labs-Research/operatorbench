# Solution note: d1035_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2129
- `collected`: 3034352.22
- `refunded_to_payment`: 231017.48
- `store_credit_issued`: 49332.11
- `refund_rate_pct`: 9.24
- `store_credit_share_pct`: 17.6

## What moves the answer

- **store_time** moves `paid_orders` from 2129 (true) to 2121 (if believed), `collected` from 3034352.22 (true) to 3031431.64 (if believed), `refunded_to_payment` from 231017.48 (true) to 226340.9 (if believed), `refund_rate_pct` from 9.24 (true) to 9.09 (if believed), `store_credit_share_pct` from 17.6 (true) to 17.9 (if believed)
- **shop_cash** moves `refunded_to_payment` from 231017.48 (true) to 230997.48 (if believed), `store_credit_issued` from 49332.11 (true) to 49352.11 (if believed)
  Orders in this store that carry it (first 5): #9753, #13502, #17883, #18866, #20118
- **no_feed** moves `paid_orders` from 2129 (true) to 2059 (if believed), `collected` from 3034352.22 (true) to 2954640.22 (if believed), `refunded_to_payment` from 231017.48 (true) to 163953.03 (if believed), `store_credit_issued` from 49332.11 (true) to 36724.91 (if believed), `refund_rate_pct` from 9.24 (true) to 6.79 (if believed), `store_credit_share_pct` from 17.6 (true) to 18.3 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `paid_orders` from 2129 (true) to 2159 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

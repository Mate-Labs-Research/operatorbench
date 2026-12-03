# Solution note: d1005_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `start15_new_customers`: 1716
- `start15_avg_basket`: 126.39
- `start15_discount_total`: 41519.28
- `start15_repeat_60d_pct`: 18.82
- `welcome15_new_customers`: 1099
- `welcome15_avg_basket`: 177.23
- `welcome15_discount_total`: 19977.99
- `welcome15_repeat_60d_pct`: 20.56

## What moves the answer

- **addon** moves `start15_avg_basket` from 126.39 (true) to 127.33 (if believed), `start15_discount_total` from 41519.28 (true) to 41784.57 (if believed), `welcome15_avg_basket` from 177.23 (true) to 178.27 (if believed), `welcome15_discount_total` from 19977.99 (true) to 20147.6 (if believed)
  Orders in this store that carry it (first 12): #5384, #5904, #5987, #6022, #6412, #7101, #7609, #7852, #7909, #8389, #8955, #9470
- **store_time** moves `start15_new_customers` from 1716 (true) to 1715 (if believed), `start15_avg_basket` from 126.39 (true) to 126.24 (if believed), `start15_discount_total` from 41519.28 (true) to 41450.43 (if believed), `start15_repeat_60d_pct` from 18.82 (true) to 18.89 (if believed), `welcome15_new_customers` from 1099 (true) to 1104 (if believed), `welcome15_avg_basket` from 177.23 (true) to 176.83 (if believed), `welcome15_discount_total` from 19977.99 (true) to 20052.99 (if believed)
- **cancel_refund** moves `start15_new_customers` from 1716 (true) to 1719 (if believed), `start15_avg_basket` from 126.39 (true) to 126.3 (if believed), `start15_discount_total` from 41519.28 (true) to 41559.69 (if believed), `start15_repeat_60d_pct` from 18.82 (true) to 18.91 (if believed), `welcome15_new_customers` from 1099 (true) to 1100 (if believed), `welcome15_avg_basket` from 177.23 (true) to 177.44 (if believed), `welcome15_discount_total` from 19977.99 (true) to 19992.99 (if believed), `welcome15_repeat_60d_pct` from 20.56 (true) to 20.64 (if believed)
  Orders in this store that carry it (first 12): #4678, #5396, #6225, #6609, #6775, #7009, #7679, #8418, #8587, #8672, #8691, #8753
- **no_feed** moves `start15_new_customers` from 1716 (true) to 1709 (if believed), `start15_avg_basket` from 126.39 (true) to 126.61 (if believed), `start15_discount_total` from 41519.28 (true) to 41370.07 (if believed), `start15_repeat_60d_pct` from 18.82 (true) to 18.72 (if believed), `welcome15_new_customers` from 1099 (true) to 1097 (if believed), `welcome15_avg_basket` from 177.23 (true) to 177.28 (if believed), `welcome15_discount_total` from 19977.99 (true) to 19947.99 (if believed), `welcome15_repeat_60d_pct` from 20.56 (true) to 20.51 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `start15_new_customers` from 1716 (true) to 1715 (if believed), `start15_avg_basket` from 126.39 (true) to 126.26 (if believed), `start15_discount_total` from 41519.28 (true) to 41457.93 (if believed), `start15_repeat_60d_pct` from 18.82 (true) to 19.36 (if believed), `welcome15_repeat_60d_pct` from 20.56 (true) to 21.38 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

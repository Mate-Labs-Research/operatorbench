# Solution note: d1004_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `join15_new_customers`: 1640
- `join15_avg_basket`: 28.93
- `join15_discount_total`: 13218.53
- `join15_repeat_60d_pct`: 22.13
- `newbie25_new_customers`: 101
- `newbie25_avg_basket`: 71.86
- `newbie25_discount_total`: 3142.4
- `newbie25_repeat_60d_pct`: 23.76

## What moves the answer

- **addon** moves `join15_avg_basket` from 28.93 (true) to 29.26 (if believed), `join15_discount_total` from 13218.53 (true) to 13228.78 (if believed)
  Orders in this store that carry it (first 3): #6341, #9746, #28882
- **store_time** moves `join15_avg_basket` from 28.93 (true) to 28.84 (if believed), `join15_discount_total` from 13218.53 (true) to 13212.36 (if believed), `join15_repeat_60d_pct` from 22.13 (true) to 22.32 (if believed), `newbie25_new_customers` from 101 (true) to 100 (if believed), `newbie25_avg_basket` from 71.86 (true) to 71.81 (if believed), `newbie25_discount_total` from 3142.4 (true) to 3117.4 (if believed), `newbie25_repeat_60d_pct` from 23.76 (true) to 24.0 (if believed)
- **cancel_refund** moves `join15_new_customers` from 1640 (true) to 1649 (if believed), `join15_avg_basket` from 28.93 (true) to 28.95 (if believed), `join15_discount_total` from 13218.53 (true) to 13281.37 (if believed), `join15_repeat_60d_pct` from 22.13 (true) to 22.2 (if believed), `newbie25_new_customers` from 101 (true) to 102 (if believed), `newbie25_avg_basket` from 71.86 (true) to 71.73 (if believed), `newbie25_discount_total` from 3142.4 (true) to 3172.6 (if believed), `newbie25_repeat_60d_pct` from 23.76 (true) to 23.53 (if believed)
  Orders in this store that carry it (first 12): #4949, #4959, #4987, #5009, #5634, #6240, #6369, #6414, #6725, #7438, #7671, #7753
- **no_feed** moves `join15_new_customers` from 1640 (true) to 1636 (if believed), `join15_avg_basket` from 28.93 (true) to 28.95 (if believed), `join15_discount_total` from 13218.53 (true) to 13203.83 (if believed), `join15_repeat_60d_pct` from 22.13 (true) to 22.07 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `join15_repeat_60d_pct` from 22.13 (true) to 22.38 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

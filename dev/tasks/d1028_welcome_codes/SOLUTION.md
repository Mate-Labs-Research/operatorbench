# Solution note: d1028_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `join20_new_customers`: 1448
- `join20_avg_basket`: 147.15
- `join20_discount_total`: 68620.86
- `join20_repeat_60d_pct`: 71.96
- `start10_new_customers`: 1237
- `start10_avg_basket`: 205.19
- `start10_discount_total`: 30202.95
- `start10_repeat_60d_pct`: 73.08

## What moves the answer

- **addon** moves `join20_avg_basket` from 147.15 (true) to 149.4 (if believed), `join20_discount_total` from 68620.86 (true) to 68634.44 (if believed), `start10_avg_basket` from 205.19 (true) to 207.94 (if believed), `start10_discount_total` from 30202.95 (true) to 30232.75 (if believed)
  Orders in this store that carry it (first 2): #PW5310, #PW21270
- **store_time** moves `join20_avg_basket` from 147.15 (true) to 146.84 (if believed), `join20_discount_total` from 68620.86 (true) to 68416.2 (if believed), `join20_repeat_60d_pct` from 71.96 (true) to 72.03 (if believed), `start10_new_customers` from 1237 (true) to 1239 (if believed), `start10_avg_basket` from 205.19 (true) to 205.27 (if believed), `start10_discount_total` from 30202.95 (true) to 30210.15 (if believed), `start10_repeat_60d_pct` from 73.08 (true) to 73.04 (if believed)
- **cancel_refund** moves `join20_new_customers` from 1448 (true) to 1453 (if believed), `join20_avg_basket` from 147.15 (true) to 147.51 (if believed), `join20_discount_total` from 68620.86 (true) to 69009.28 (if believed), `join20_repeat_60d_pct` from 71.96 (true) to 72.06 (if believed), `start10_new_customers` from 1237 (true) to 1240 (if believed), `start10_avg_basket` from 205.19 (true) to 205.45 (if believed), `start10_discount_total` from 30202.95 (true) to 30237.15 (if believed), `start10_repeat_60d_pct` from 73.08 (true) to 73.15 (if believed)
  Orders in this store that carry it (first 12): #PW3581, #PW3786, #PW4514, #PW4988, #PW5121, #PW5157, #PW6527, #PW6640, #PW7408, #PW7587, #PW8023, #PW8774
- **no_feed** moves `join20_new_customers` from 1448 (true) to 1447 (if believed), `join20_avg_basket` from 147.15 (true) to 147.0 (if believed), `join20_discount_total` from 68620.86 (true) to 68520.38 (if believed), `join20_repeat_60d_pct` from 71.96 (true) to 71.94 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

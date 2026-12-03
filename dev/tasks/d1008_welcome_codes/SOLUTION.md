# Solution note: d1008_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first10_new_customers`: 1405
- `first10_avg_basket`: 168.85
- `first10_discount_total`: 47937.03
- `first10_repeat_60d_pct`: 17.58
- `join25_new_customers`: 1368
- `join25_avg_basket`: 162.09
- `join25_discount_total`: 55708.2
- `join25_repeat_60d_pct`: 19.52

## What moves the answer

- **addon** moves `first10_avg_basket` from 168.85 (true) to 170.88 (if believed), `join25_avg_basket` from 162.09 (true) to 164.05 (if believed)
- **imported** moves `first10_new_customers` from 1405 (true) to 1407 (if believed), `first10_avg_basket` from 168.85 (true) to 168.84 (if believed), `first10_discount_total` from 47937.03 (true) to 47973.3 (if believed), `first10_repeat_60d_pct` from 17.58 (true) to 17.56 (if believed), `join25_new_customers` from 1368 (true) to 1367 (if believed), `join25_avg_basket` from 162.09 (true) to 162.15 (if believed), `join25_discount_total` from 55708.2 (true) to 55683.2 (if believed), `join25_repeat_60d_pct` from 19.52 (true) to 19.53 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `first10_new_customers` from 1405 (true) to 1403 (if believed), `first10_avg_basket` from 168.85 (true) to 168.54 (if believed), `first10_discount_total` from 47937.03 (true) to 47851.47 (if believed), `first10_repeat_60d_pct` from 17.58 (true) to 17.68 (if believed), `join25_new_customers` from 1368 (true) to 1367 (if believed), `join25_avg_basket` from 162.09 (true) to 161.91 (if believed), `join25_discount_total` from 55708.2 (true) to 55708.93 (if believed), `join25_repeat_60d_pct` from 19.52 (true) to 19.6 (if believed)
- **cancel_refund** moves `first10_new_customers` from 1405 (true) to 1406 (if believed), `first10_avg_basket` from 168.85 (true) to 169.05 (if believed), `first10_discount_total` from 47937.03 (true) to 48007.62 (if believed), `first10_repeat_60d_pct` from 17.58 (true) to 17.57 (if believed), `join25_new_customers` from 1368 (true) to 1370 (if believed), `join25_avg_basket` from 162.09 (true) to 162.1 (if believed), `join25_discount_total` from 55708.2 (true) to 55758.2 (if believed), `join25_repeat_60d_pct` from 19.52 (true) to 19.49 (if believed)
  Orders in this store that carry it (first 12): #9228, #11691, #13216, #14169, #14807, #14916, #15459, #17035, #20338, #22297, #22885, #27875
- **no_feed** moves `first10_new_customers` from 1405 (true) to 1403 (if believed), `first10_avg_basket` from 168.85 (true) to 168.72 (if believed), `first10_discount_total` from 47937.03 (true) to 47824.79 (if believed), `first10_repeat_60d_pct` from 17.58 (true) to 17.61 (if believed), `join25_new_customers` from 1368 (true) to 1366 (if believed), `join25_avg_basket` from 162.09 (true) to 162.17 (if believed), `join25_discount_total` from 55708.2 (true) to 55645.24 (if believed), `join25_repeat_60d_pct` from 19.52 (true) to 19.47 (if believed)
  Orders in this store that carry it (first 12): #9598, #9615, #9685, #9804, #10036, #10574, #10806, #10953, #12169, #12733, #12870, #13019
- **paid_status** moves `first10_new_customers` from 1405 (true) to 1404 (if believed), `first10_avg_basket` from 168.85 (true) to 168.83 (if believed), `first10_discount_total` from 47937.03 (true) to 47914.75 (if believed), `first10_repeat_60d_pct` from 17.58 (true) to 17.66 (if believed), `join25_repeat_60d_pct` from 19.52 (true) to 19.96 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1029_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `start15_new_customers`: 635
- `start15_avg_basket`: 78.28
- `start15_discount_total`: 15122.61
- `start15_repeat_60d_pct`: 21.42
- `newbie15_new_customers`: 408
- `newbie15_avg_basket`: 127.99
- `newbie15_discount_total`: 12630.56
- `newbie15_repeat_60d_pct`: 20.34

## What moves the answer

- **store_time** moves `start15_new_customers` from 635 (true) to 636 (if believed), `start15_avg_basket` from 78.28 (true) to 77.93 (if believed), `start15_discount_total` from 15122.61 (true) to 15075.7 (if believed), `start15_repeat_60d_pct` from 21.42 (true) to 21.54 (if believed), `newbie15_new_customers` from 408 (true) to 404 (if believed), `newbie15_avg_basket` from 127.99 (true) to 128.56 (if believed), `newbie15_discount_total` from 12630.56 (true) to 12532.46 (if believed), `newbie15_repeat_60d_pct` from 20.34 (true) to 20.3 (if believed)
- **no_feed** moves `start15_new_customers` from 635 (true) to 627 (if believed), `start15_avg_basket` from 78.28 (true) to 77.66 (if believed), `start15_discount_total` from 15122.61 (true) to 14775.56 (if believed), `start15_repeat_60d_pct` from 21.42 (true) to 20.73 (if believed), `newbie15_new_customers` from 408 (true) to 405 (if believed), `newbie15_avg_basket` from 127.99 (true) to 127.13 (if believed), `newbie15_discount_total` from 12630.56 (true) to 12585.56 (if believed), `newbie15_repeat_60d_pct` from 20.34 (true) to 19.26 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `start15_repeat_60d_pct` from 21.42 (true) to 22.2 (if believed), `newbie15_repeat_60d_pct` from 20.34 (true) to 21.32 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

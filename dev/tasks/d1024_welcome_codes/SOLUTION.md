# Solution note: d1024_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first10_new_customers`: 125
- `first10_avg_basket`: 93.99
- `first10_discount_total`: 3944.46
- `first10_repeat_60d_pct`: 20.8
- `join20_new_customers`: 73
- `join20_avg_basket`: 116.24
- `join20_discount_total`: 2941.07
- `join20_repeat_60d_pct`: 15.07

## What moves the answer

- **addon** moves `first10_avg_basket` from 93.99 (true) to 94.26 (if believed), `join20_avg_basket` from 116.24 (true) to 116.6 (if believed)
  Orders in this store that carry it (first 3): #5986, #8092, #11323
- **store_time** moves `first10_avg_basket` from 93.99 (true) to 93.51 (if believed), `first10_discount_total` from 3944.46 (true) to 3934.36 (if believed)
- **paid_status** moves `first10_repeat_60d_pct` from 20.8 (true) to 21.6 (if believed), `join20_repeat_60d_pct` from 15.07 (true) to 17.81 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

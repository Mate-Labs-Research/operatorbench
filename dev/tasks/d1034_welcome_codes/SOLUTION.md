# Solution note: d1034_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `start10_new_customers`: 1303
- `start10_avg_basket`: 140.02
- `start10_discount_total`: 35871.08
- `start10_repeat_60d_pct`: 17.04
- `newbie10_new_customers`: 882
- `newbie10_avg_basket`: 200.5
- `newbie10_discount_total`: 22471.56
- `newbie10_repeat_60d_pct`: 17.35

## What moves the answer

- **addon** moves `start10_avg_basket` from 140.02 (true) to 141.27 (if believed), `start10_discount_total` from 35871.08 (true) to 36154.52 (if believed), `newbie10_avg_basket` from 200.5 (true) to 202.14 (if believed), `newbie10_discount_total` from 22471.56 (true) to 22690.76 (if believed)
  Orders in this store that carry it (first 12): #7383, #7523, #7845, #8121, #8430, #8805, #9649, #10182, #10197, #12796, #13215, #13300
- **store_time** moves `start10_new_customers` from 1303 (true) to 1301 (if believed), `start10_avg_basket` from 140.02 (true) to 140.36 (if believed), `start10_discount_total` from 35871.08 (true) to 35889.08 (if believed), `start10_repeat_60d_pct` from 17.04 (true) to 17.06 (if believed), `newbie10_new_customers` from 882 (true) to 885 (if believed), `newbie10_avg_basket` from 200.5 (true) to 200.8 (if believed), `newbie10_discount_total` from 22471.56 (true) to 22501.56 (if believed), `newbie10_repeat_60d_pct` from 17.35 (true) to 17.4 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

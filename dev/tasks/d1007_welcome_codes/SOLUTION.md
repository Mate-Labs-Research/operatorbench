# Solution note: d1007_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first15_new_customers`: 547
- `first15_avg_basket`: 63.54
- `first15_discount_total`: 10102.82
- `first15_repeat_60d_pct`: 16.27
- `start10_new_customers`: 182
- `start10_avg_basket`: 137.28
- `start10_discount_total`: 3930.33
- `start10_repeat_60d_pct`: 19.23

## What moves the answer

- **store_time** moves `first15_new_customers` from 547 (true) to 543 (if believed), `first15_avg_basket` from 63.54 (true) to 63.32 (if believed), `first15_discount_total` from 10102.82 (true) to 10031.46 (if believed), `first15_repeat_60d_pct` from 16.27 (true) to 16.39 (if believed)
- **cancel_refund** moves `start10_new_customers` from 182 (true) to 183 (if believed), `start10_avg_basket` from 137.28 (true) to 137.21 (if believed), `start10_discount_total` from 3930.33 (true) to 3955.33 (if believed), `start10_repeat_60d_pct` from 19.23 (true) to 19.13 (if believed)
  Orders in this store that carry it (first 7): #2510, #10357, #12127, #13144, #16841, #19349, #22140
- **paid_status** moves `first15_repeat_60d_pct` from 16.27 (true) to 18.28 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

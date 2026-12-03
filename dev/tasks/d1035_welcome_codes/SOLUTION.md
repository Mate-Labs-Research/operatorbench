# Solution note: d1035_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first15_new_customers`: 2778
- `first15_avg_basket`: 1208.52
- `first15_discount_total`: 955160.91
- `first15_repeat_60d_pct`: 17.42
- `welcome15_new_customers`: 2902
- `welcome15_avg_basket`: 1397.06
- `welcome15_discount_total`: 439010.46
- `welcome15_repeat_60d_pct`: 17.33

## What moves the answer

- **addon** moves `first15_avg_basket` from 1208.52 (true) to 1210.66 (if believed), `welcome15_avg_basket` from 1397.06 (true) to 1399.28 (if believed)
  Orders in this store that carry it (first 4): #17936, #23400, #24155, #29812
- **store_time** moves `first15_new_customers` from 2778 (true) to 2777 (if believed), `first15_avg_basket` from 1208.52 (true) to 1208.7 (if believed), `first15_discount_total` from 955160.91 (true) to 951479.53 (if believed), `first15_repeat_60d_pct` from 17.42 (true) to 17.5 (if believed), `welcome15_new_customers` from 2902 (true) to 2905 (if believed), `welcome15_avg_basket` from 1397.06 (true) to 1401.31 (if believed), `welcome15_discount_total` from 439010.46 (true) to 438057.09 (if believed), `welcome15_repeat_60d_pct` from 17.33 (true) to 17.31 (if believed)
- **cancel_refund** moves `first15_new_customers` from 2778 (true) to 2779 (if believed), `first15_avg_basket` from 1208.52 (true) to 1208.15 (if believed), `first15_discount_total` from 955160.91 (true) to 955260.42 (if believed)
  Orders in this store that carry it (first 1): #18615
- **no_feed** moves `first15_new_customers` from 2778 (true) to 2675 (if believed), `first15_avg_basket` from 1208.52 (true) to 1215.78 (if believed), `first15_discount_total` from 955160.91 (true) to 926023.7 (if believed), `first15_repeat_60d_pct` from 17.42 (true) to 16.67 (if believed), `welcome15_new_customers` from 2902 (true) to 2784 (if believed), `welcome15_avg_basket` from 1397.06 (true) to 1407.43 (if believed), `welcome15_discount_total` from 439010.46 (true) to 423814.9 (if believed), `welcome15_repeat_60d_pct` from 17.33 (true) to 16.85 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `first15_repeat_60d_pct` from 17.42 (true) to 17.71 (if believed), `welcome15_new_customers` from 2902 (true) to 2901 (if believed), `welcome15_avg_basket` from 1397.06 (true) to 1397.36 (if believed), `welcome15_discount_total` from 439010.46 (true) to 438995.46 (if believed), `welcome15_repeat_60d_pct` from 17.33 (true) to 17.55 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

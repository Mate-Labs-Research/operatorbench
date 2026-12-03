# Solution note: d1039_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `hi15_new_customers`: 1049
- `hi15_avg_basket`: 57.37
- `hi15_discount_total`: 13093.12
- `hi15_repeat_60d_pct`: 71.31
- `join25_new_customers`: 401
- `join25_avg_basket`: 80.01
- `join25_discount_total`: 12339.85
- `join25_repeat_60d_pct`: 68.33

## What moves the answer

- **addon** moves `hi15_avg_basket` from 57.37 (true) to 57.86 (if believed), `hi15_discount_total` from 13093.12 (true) to 13142.43 (if believed), `join25_avg_basket` from 80.01 (true) to 80.38 (if believed), `join25_discount_total` from 12339.85 (true) to 12346.14 (if believed)
  Orders in this store that carry it (first 2): #22038, #25106
- **store_time** moves `hi15_new_customers` from 1049 (true) to 1052 (if believed), `hi15_avg_basket` from 57.37 (true) to 57.52 (if believed), `hi15_discount_total` from 13093.12 (true) to 13202.72 (if believed), `hi15_repeat_60d_pct` from 71.31 (true) to 71.2 (if believed), `join25_new_customers` from 401 (true) to 403 (if believed), `join25_avg_basket` from 80.01 (true) to 79.76 (if believed), `join25_discount_total` from 12339.85 (true) to 12401.84 (if believed), `join25_repeat_60d_pct` from 68.33 (true) to 68.24 (if believed)
- **paid_status** moves `hi15_repeat_60d_pct` from 71.31 (true) to 72.26 (if believed), `join25_new_customers` from 401 (true) to 400 (if believed), `join25_avg_basket` from 80.01 (true) to 79.83 (if believed), `join25_discount_total` from 12339.85 (true) to 12314.85 (if believed), `join25_repeat_60d_pct` from 68.33 (true) to 68.5 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1002_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi20_new_customers`: 1190
- `hi20_avg_basket`: 44.93
- `hi20_discount_total`: 16136.33
- `hi20_repeat_60d_pct`: 71.6
- `welcome25_new_customers`: 295
- `welcome25_avg_basket`: 125.66
- `welcome25_discount_total`: 9046.03
- `welcome25_repeat_60d_pct`: 75.25

## What moves the answer

- **store_time** moves `hi20_new_customers` from 1190 (true) to 1193 (if believed), `hi20_avg_basket` from 44.93 (true) to 45.03 (if believed), `hi20_discount_total` from 16136.33 (true) to 16215.24 (if believed), `hi20_repeat_60d_pct` from 71.6 (true) to 71.67 (if believed), `welcome25_avg_basket` from 125.66 (true) to 126.15 (if believed), `welcome25_discount_total` from 9046.03 (true) to 9079.93 (if believed)
- **cancel_refund** moves `hi20_new_customers` from 1190 (true) to 1191 (if believed), `hi20_avg_basket` from 44.93 (true) to 44.97 (if believed), `hi20_discount_total` from 16136.33 (true) to 16159.01 (if believed), `hi20_repeat_60d_pct` from 71.6 (true) to 71.7 (if believed), `welcome25_new_customers` from 295 (true) to 296 (if believed), `welcome25_avg_basket` from 125.66 (true) to 125.53 (if believed), `welcome25_discount_total` from 9046.03 (true) to 9096.23 (if believed), `welcome25_repeat_60d_pct` from 75.25 (true) to 75.34 (if believed)
  Orders in this store that carry it (first 12): #7229, #7909, #8374, #8435, #9199, #9436, #9889, #10091, #10234, #10808, #10948, #11165
- **paid_status** moves `hi20_new_customers` from 1190 (true) to 1189 (if believed), `hi20_avg_basket` from 44.93 (true) to 44.94 (if believed), `hi20_discount_total` from 16136.33 (true) to 16128.23 (if believed), `hi20_repeat_60d_pct` from 71.6 (true) to 72.67 (if believed), `welcome25_repeat_60d_pct` from 75.25 (true) to 76.27 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

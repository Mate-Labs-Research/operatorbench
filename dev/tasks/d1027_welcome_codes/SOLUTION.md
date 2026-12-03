# Solution note: d1027_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first15_new_customers`: 306
- `first15_avg_basket`: 100.26
- `first15_discount_total`: 8008.86
- `first15_repeat_60d_pct`: 20.59
- `hello25_new_customers`: 193
- `hello25_avg_basket`: 129.58
- `hello25_discount_total`: 6988.83
- `hello25_repeat_60d_pct`: 24.35

## What moves the answer

- **addon** moves `first15_avg_basket` from 100.26 (true) to 100.61 (if believed)
- **store_time** moves `hello25_new_customers` from 193 (true) to 194 (if believed), `hello25_avg_basket` from 129.58 (true) to 129.62 (if believed), `hello25_discount_total` from 6988.83 (true) to 7026.23 (if believed), `hello25_repeat_60d_pct` from 24.35 (true) to 24.23 (if believed)
- **no_feed** moves `first15_new_customers` from 306 (true) to 300 (if believed), `first15_avg_basket` from 100.26 (true) to 99.89 (if believed), `first15_discount_total` from 8008.86 (true) to 7698.79 (if believed), `first15_repeat_60d_pct` from 20.59 (true) to 20.33 (if believed), `hello25_repeat_60d_pct` from 24.35 (true) to 23.32 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `first15_repeat_60d_pct` from 20.59 (true) to 22.55 (if believed), `hello25_repeat_60d_pct` from 24.35 (true) to 26.42 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

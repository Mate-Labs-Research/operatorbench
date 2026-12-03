# Solution note: d1030_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello10_new_customers`: 1376
- `hello10_avg_basket`: 406.07
- `hello10_discount_total`: 76263.99
- `hello10_repeat_60d_pct`: 21.58
- `start25_new_customers`: 1225
- `start25_avg_basket`: 455.42
- `start25_discount_total`: 49393.31
- `start25_repeat_60d_pct`: 21.39

## What moves the answer

- **addon** moves `hello10_avg_basket` from 406.07 (true) to 407.0 (if believed), `start25_avg_basket` from 455.42 (true) to 456.37 (if believed)
- **store_time** moves `hello10_new_customers` from 1376 (true) to 1375 (if believed), `hello10_avg_basket` from 406.07 (true) to 405.5 (if believed), `hello10_discount_total` from 76263.99 (true) to 75688.54 (if believed), `hello10_repeat_60d_pct` from 21.58 (true) to 21.6 (if believed), `start25_new_customers` from 1225 (true) to 1223 (if believed), `start25_avg_basket` from 455.42 (true) to 456.9 (if believed), `start25_discount_total` from 49393.31 (true) to 49143.46 (if believed), `start25_repeat_60d_pct` from 21.39 (true) to 21.42 (if believed)
- **no_feed** moves `hello10_new_customers` from 1376 (true) to 1366 (if believed), `hello10_avg_basket` from 406.07 (true) to 406.78 (if believed), `hello10_discount_total` from 76263.99 (true) to 75858.8 (if believed), `hello10_repeat_60d_pct` from 21.58 (true) to 21.67 (if believed), `start25_new_customers` from 1225 (true) to 1216 (if believed), `start25_avg_basket` from 455.42 (true) to 456.27 (if believed), `start25_discount_total` from 49393.31 (true) to 48917.21 (if believed), `start25_repeat_60d_pct` from 21.39 (true) to 21.3 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `hello10_new_customers` from 1376 (true) to 1375 (if believed), `hello10_avg_basket` from 406.07 (true) to 406.09 (if believed), `hello10_discount_total` from 76263.99 (true) to 76221.99 (if believed), `hello10_repeat_60d_pct` from 21.58 (true) to 23.56 (if believed), `start25_new_customers` from 1225 (true) to 1224 (if believed), `start25_avg_basket` from 455.42 (true) to 455.68 (if believed), `start25_discount_total` from 49393.31 (true) to 49368.31 (if believed), `start25_repeat_60d_pct` from 21.39 (true) to 23.37 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

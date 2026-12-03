# Solution note: d1022_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first10_new_customers`: 2372
- `first10_avg_basket`: 32.03
- `first10_discount_total`: 14977.88
- `first10_repeat_60d_pct`: 17.62
- `newbie25_new_customers`: 310
- `newbie25_avg_basket`: 60.58
- `newbie25_discount_total`: 9112.0
- `newbie25_repeat_60d_pct`: 20.97

## What moves the answer

- **addon** moves `first10_avg_basket` from 32.03 (true) to 32.61 (if believed), `newbie25_avg_basket` from 60.58 (true) to 61.35 (if believed)
  Orders in this store that carry it (first 6): #2836, #4906, #21488, #24100, #24386, #24570
- **store_time** moves `first10_new_customers` from 2372 (true) to 2383 (if believed), `first10_avg_basket` from 32.03 (true) to 32.02 (if believed), `first10_discount_total` from 14977.88 (true) to 15178.85 (if believed), `newbie25_new_customers` from 310 (true) to 309 (if believed), `newbie25_avg_basket` from 60.58 (true) to 60.64 (if believed), `newbie25_discount_total` from 9112.0 (true) to 9082.2 (if believed), `newbie25_repeat_60d_pct` from 20.97 (true) to 21.04 (if believed)
- **no_feed** moves `newbie25_new_customers` from 310 (true) to 309 (if believed), `newbie25_avg_basket` from 60.58 (true) to 60.56 (if believed), `newbie25_discount_total` from 9112.0 (true) to 9087.0 (if believed), `newbie25_repeat_60d_pct` from 20.97 (true) to 21.04 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `first10_repeat_60d_pct` from 17.62 (true) to 18.25 (if believed), `newbie25_repeat_60d_pct` from 20.97 (true) to 22.26 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

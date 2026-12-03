# Solution note: d1006_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `hello20_new_customers`: 713
- `hello20_avg_basket`: 69.16
- `hello20_discount_total`: 17924.61
- `hello20_repeat_60d_pct`: 18.23
- `first10_new_customers`: 433
- `first10_avg_basket`: 106.91
- `first10_discount_total`: 9650.78
- `first10_repeat_60d_pct`: 17.55

## What moves the answer

- **store_time** moves `hello20_new_customers` from 713 (true) to 714 (if believed), `hello20_avg_basket` from 69.16 (true) to 69.21 (if believed), `hello20_discount_total` from 17924.61 (true) to 17925.41 (if believed), `hello20_repeat_60d_pct` from 18.23 (true) to 18.35 (if believed), `first10_new_customers` from 433 (true) to 435 (if believed), `first10_avg_basket` from 106.91 (true) to 107.26 (if believed), `first10_discount_total` from 9650.78 (true) to 9637.48 (if believed), `first10_repeat_60d_pct` from 17.55 (true) to 17.24 (if believed)
- **no_feed** moves `hello20_new_customers` from 713 (true) to 704 (if believed), `hello20_avg_basket` from 69.16 (true) to 69.49 (if believed), `hello20_discount_total` from 17924.61 (true) to 17796.45 (if believed), `hello20_repeat_60d_pct` from 18.23 (true) to 18.04 (if believed), `first10_new_customers` from 433 (true) to 432 (if believed), `first10_avg_basket` from 106.91 (true) to 106.79 (if believed), `first10_discount_total` from 9650.78 (true) to 9598.79 (if believed), `first10_repeat_60d_pct` from 17.55 (true) to 17.36 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `hello20_repeat_60d_pct` from 18.23 (true) to 19.07 (if believed), `first10_repeat_60d_pct` from 17.55 (true) to 18.01 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

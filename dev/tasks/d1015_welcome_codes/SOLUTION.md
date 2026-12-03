# Solution note: d1015_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `first20_new_customers`: 1004
- `first20_avg_basket`: 34.83
- `first20_discount_total`: 10246.35
- `first20_repeat_60d_pct`: 73.11
- `hello10_new_customers`: 296
- `hello10_avg_basket`: 78.14
- `hello10_discount_total`: 3930.27
- `hello10_repeat_60d_pct`: 68.24

## What moves the answer

- **store_time** moves `first20_new_customers` from 1004 (true) to 1001 (if believed), `first20_avg_basket` from 34.83 (true) to 34.71 (if believed), `first20_discount_total` from 10246.35 (true) to 10189.93 (if believed), `first20_repeat_60d_pct` from 73.11 (true) to 73.03 (if believed), `hello10_avg_basket` from 78.14 (true) to 78.02 (if believed), `hello10_repeat_60d_pct` from 68.24 (true) to 67.91 (if believed)
- **cancel_refund** moves `first20_new_customers` from 1004 (true) to 1006 (if believed), `first20_avg_basket` from 34.83 (true) to 34.84 (if believed), `first20_discount_total` from 10246.35 (true) to 10265.42 (if believed), `first20_repeat_60d_pct` from 73.11 (true) to 73.16 (if believed), `hello10_new_customers` from 296 (true) to 300 (if believed), `hello10_avg_basket` from 78.14 (true) to 78.02 (if believed), `hello10_discount_total` from 3930.27 (true) to 3983.27 (if believed), `hello10_repeat_60d_pct` from 68.24 (true) to 67.67 (if believed)
  Orders in this store that carry it (first 12): #5739, #6031, #6708, #7560, #7649, #7783, #8137, #8456, #9389, #9758, #9796, #10066
- **no_feed** moves `first20_new_customers` from 1004 (true) to 885 (if believed), `first20_avg_basket` from 34.83 (true) to 35.3 (if believed), `first20_discount_total` from 10246.35 (true) to 9247.01 (if believed), `first20_repeat_60d_pct` from 73.11 (true) to 70.51 (if believed), `hello10_new_customers` from 296 (true) to 269 (if believed), `hello10_avg_basket` from 78.14 (true) to 77.95 (if believed), `hello10_discount_total` from 3930.27 (true) to 3660.27 (if believed), `hello10_repeat_60d_pct` from 68.24 (true) to 64.31 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `first20_repeat_60d_pct` from 73.11 (true) to 73.31 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

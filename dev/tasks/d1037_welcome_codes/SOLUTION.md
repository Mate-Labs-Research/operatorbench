# Solution note: d1037_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `newbie15_new_customers`: 179
- `newbie15_avg_basket`: 139.1
- `newbie15_discount_total`: 6911.74
- `newbie15_repeat_60d_pct`: 17.88
- `welcome15_new_customers`: 175
- `welcome15_avg_basket`: 181.89
- `welcome15_discount_total`: 5833.26
- `welcome15_repeat_60d_pct`: 14.29

## What moves the answer

- **store_time** moves `newbie15_new_customers` from 179 (true) to 178 (if believed), `newbie15_avg_basket` from 139.1 (true) to 138.64 (if believed), `newbie15_discount_total` from 6911.74 (true) to 6872.77 (if believed), `newbie15_repeat_60d_pct` from 17.88 (true) to 17.42 (if believed)
- **no_feed** moves `newbie15_new_customers` from 179 (true) to 177 (if believed), `newbie15_avg_basket` from 139.1 (true) to 139.84 (if believed), `newbie15_discount_total` from 6911.74 (true) to 6877.07 (if believed), `newbie15_repeat_60d_pct` from 17.88 (true) to 18.08 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `newbie15_repeat_60d_pct` from 17.88 (true) to 20.11 (if believed), `welcome15_repeat_60d_pct` from 14.29 (true) to 18.86 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

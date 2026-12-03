# Solution note: d1021_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `join20_new_customers`: 400
- `join20_avg_basket`: 79.2
- `join20_discount_total`: 10076.86
- `join20_repeat_60d_pct`: 67.75
- `newbie20_new_customers`: 236
- `newbie20_avg_basket`: 121.33
- `newbie20_discount_total`: 6854.57
- `newbie20_repeat_60d_pct`: 72.03

## What moves the answer

- **store_time** moves `join20_avg_basket` from 79.2 (true) to 79.35 (if believed), `join20_discount_total` from 10076.86 (true) to 10092.22 (if believed), `join20_repeat_60d_pct` from 67.75 (true) to 67.5 (if believed)
- **cancel_refund** moves `newbie20_new_customers` from 236 (true) to 237 (if believed), `newbie20_avg_basket` from 121.33 (true) to 121.64 (if believed), `newbie20_discount_total` from 6854.57 (true) to 6874.57 (if believed), `newbie20_repeat_60d_pct` from 72.03 (true) to 72.15 (if believed)
  Orders in this store that carry it (first 2): #14191, #18217
- **paid_status** moves `join20_repeat_60d_pct` from 67.75 (true) to 70.75 (if believed), `newbie20_new_customers` from 236 (true) to 235 (if believed), `newbie20_avg_basket` from 121.33 (true) to 121.51 (if believed), `newbie20_discount_total` from 6854.57 (true) to 6834.57 (if believed), `newbie20_repeat_60d_pct` from 72.03 (true) to 74.04 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

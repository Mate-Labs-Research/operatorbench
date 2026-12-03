# Solution note: d1013_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello10_new_customers`: 599
- `hello10_avg_basket`: 165.26
- `hello10_discount_total`: 15484.32
- `hello10_repeat_60d_pct`: 14.86
- `welcome10_new_customers`: 490
- `welcome10_avg_basket`: 210.5
- `welcome10_discount_total`: 8355.59
- `welcome10_repeat_60d_pct`: 13.06

## What moves the answer

- **store_time** moves `hello10_new_customers` from 599 (true) to 603 (if believed), `hello10_avg_basket` from 165.26 (true) to 165.47 (if believed), `hello10_discount_total` from 15484.32 (true) to 15571.92 (if believed), `hello10_repeat_60d_pct` from 14.86 (true) to 14.76 (if believed), `welcome10_new_customers` from 490 (true) to 489 (if believed), `welcome10_avg_basket` from 210.5 (true) to 210.46 (if believed), `welcome10_discount_total` from 8355.59 (true) to 8345.59 (if believed), `welcome10_repeat_60d_pct` from 13.06 (true) to 13.29 (if believed)
- **no_feed** moves `hello10_new_customers` from 599 (true) to 598 (if believed), `hello10_avg_basket` from 165.26 (true) to 164.97 (if believed), `hello10_discount_total` from 15484.32 (true) to 15447.22 (if believed), `hello10_repeat_60d_pct` from 14.86 (true) to 14.72 (if believed)
  Orders in this store that carry it (first 12): #3768, #3992, #4182, #4421, #4553, #4572, #4717, #4751, #4764, #4964, #4973, #5023
- **paid_status** moves `hello10_repeat_60d_pct` from 14.86 (true) to 15.03 (if believed), `welcome10_repeat_60d_pct` from 13.06 (true) to 13.47 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1033_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `hi10_new_customers`: 1213
- `hi10_avg_basket`: 97.5
- `hi10_discount_total`: 26129.48
- `hi10_repeat_60d_pct`: 16.57
- `newbie20_new_customers`: 603
- `newbie20_avg_basket`: 152.67
- `newbie20_discount_total`: 21822.01
- `newbie20_repeat_60d_pct`: 15.75

## What moves the answer

- **addon** moves `hi10_avg_basket` from 97.5 (true) to 97.83 (if believed), `newbie20_avg_basket` from 152.67 (true) to 153.08 (if believed)
  Orders in this store that carry it (first 4): #SC13561, #SC20781, #SC22697, #SC25007
- **store_time** moves `hi10_new_customers` from 1213 (true) to 1211 (if believed), `hi10_avg_basket` from 97.5 (true) to 97.54 (if believed), `hi10_discount_total` from 26129.48 (true) to 25957.35 (if believed), `hi10_repeat_60d_pct` from 16.57 (true) to 16.52 (if believed), `newbie20_avg_basket` from 152.67 (true) to 152.7 (if believed), `newbie20_discount_total` from 21822.01 (true) to 21761.16 (if believed)
- **no_feed** moves `newbie20_new_customers` from 603 (true) to 602 (if believed), `newbie20_avg_basket` from 152.67 (true) to 152.64 (if believed), `newbie20_discount_total` from 21822.01 (true) to 21783.35 (if believed), `newbie20_repeat_60d_pct` from 15.75 (true) to 15.78 (if believed)
  Orders in this store that carry it (first 12): #SC4971, #SC5192, #SC5226, #SC5279, #SC5320, #SC5521, #SC5628, #SC5644, #SC5664, #SC5742, #SC5799, #SC5846
- **paid_status** moves `hi10_repeat_60d_pct` from 16.57 (true) to 17.81 (if believed), `newbie20_repeat_60d_pct` from 15.75 (true) to 16.58 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

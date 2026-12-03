# Solution note: d1020_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `join10_new_customers`: 1209
- `join10_avg_basket`: 111.49
- `join10_discount_total`: 26837.76
- `join10_repeat_60d_pct`: 17.37
- `first10_new_customers`: 791
- `first10_avg_basket`: 161.61
- `first10_discount_total`: 20248.78
- `first10_repeat_60d_pct`: 21.74

## What moves the answer

- **addon** moves `join10_avg_basket` from 111.49 (true) to 111.5 (if believed)
- **store_time** moves `join10_new_customers` from 1209 (true) to 1207 (if believed), `join10_avg_basket` from 111.49 (true) to 111.54 (if believed), `join10_discount_total` from 26837.76 (true) to 26819.5 (if believed), `join10_repeat_60d_pct` from 17.37 (true) to 17.32 (if believed), `first10_new_customers` from 791 (true) to 789 (if believed), `first10_avg_basket` from 161.61 (true) to 161.69 (if believed), `first10_discount_total` from 20248.78 (true) to 20254.48 (if believed), `first10_repeat_60d_pct` from 21.74 (true) to 21.93 (if believed)
- **cancel_refund** moves `join10_new_customers` from 1209 (true) to 1210 (if believed), `join10_avg_basket` from 111.49 (true) to 111.5 (if believed), `join10_discount_total` from 26837.76 (true) to 26851.81 (if believed), `join10_repeat_60d_pct` from 17.37 (true) to 17.36 (if believed), `first10_new_customers` from 791 (true) to 793 (if believed), `first10_avg_basket` from 161.61 (true) to 161.55 (if believed), `first10_discount_total` from 20248.78 (true) to 20268.78 (if believed), `first10_repeat_60d_pct` from 21.74 (true) to 21.69 (if believed)
  Orders in this store that carry it (first 12): #5987, #6685, #6996, #7181, #7352, #7608, #8894, #9316, #9491, #9968, #11798, #12678
- **paid_status** moves `join10_repeat_60d_pct` from 17.37 (true) to 18.86 (if believed), `first10_repeat_60d_pct` from 21.74 (true) to 23.77 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

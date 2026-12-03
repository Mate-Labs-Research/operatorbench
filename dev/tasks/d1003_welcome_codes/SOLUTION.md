# Solution note: d1003_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `newbie10_new_customers`: 536
- `newbie10_avg_basket`: 93.16
- `newbie10_discount_total`: 9985.53
- `newbie10_repeat_60d_pct`: 16.23
- `welcome10_new_customers`: 330
- `welcome10_avg_basket`: 131.54
- `welcome10_discount_total`: 6775.59
- `welcome10_repeat_60d_pct`: 15.15

## What moves the answer

- **store_time** moves `newbie10_new_customers` from 536 (true) to 538 (if believed), `newbie10_avg_basket` from 93.16 (true) to 93.21 (if believed), `newbie10_discount_total` from 9985.53 (true) to 10048.28 (if believed), `newbie10_repeat_60d_pct` from 16.23 (true) to 16.17 (if believed), `welcome10_new_customers` from 330 (true) to 333 (if believed), `welcome10_avg_basket` from 131.54 (true) to 130.89 (if believed), `welcome10_discount_total` from 6775.59 (true) to 6828.62 (if believed), `welcome10_repeat_60d_pct` from 15.15 (true) to 15.32 (if believed)
- **no_feed** moves `newbie10_new_customers` from 536 (true) to 533 (if believed), `newbie10_avg_basket` from 93.16 (true) to 93.02 (if believed), `newbie10_discount_total` from 9985.53 (true) to 9869.44 (if believed), `newbie10_repeat_60d_pct` from 16.23 (true) to 16.14 (if believed), `welcome10_new_customers` from 330 (true) to 329 (if believed), `welcome10_avg_basket` from 131.54 (true) to 131.68 (if believed), `welcome10_discount_total` from 6775.59 (true) to 6733.85 (if believed), `welcome10_repeat_60d_pct` from 15.15 (true) to 15.2 (if believed)
  Orders in this store that carry it (first 12): #NW8885, #NW9050, #NW9106, #NW9185, #NW9327, #NW9712, #NW9818, #NW9946, #NW10030, #NW10107, #NW10794, #NW10859
- **paid_status** moves `newbie10_new_customers` from 536 (true) to 535 (if believed), `newbie10_avg_basket` from 93.16 (true) to 93.21 (if believed), `newbie10_discount_total` from 9985.53 (true) to 9978.13 (if believed), `newbie10_repeat_60d_pct` from 16.23 (true) to 17.38 (if believed), `welcome10_repeat_60d_pct` from 15.15 (true) to 16.36 (if believed)
  Orders in this store that carry it (first 12): #NW8996, #NW9004, #NW9024, #NW9087, #NW9100, #NW9123, #NW9247, #NW9322, #NW9336, #NW9355, #NW9421, #NW9422

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

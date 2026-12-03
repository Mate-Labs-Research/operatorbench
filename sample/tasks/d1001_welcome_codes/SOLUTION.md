# Solution note: d1001_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi10_new_customers`: 1228
- `hi10_avg_basket`: 145.13
- `hi10_discount_total`: 29665.95
- `hi10_repeat_60d_pct`: 17.51
- `start20_new_customers`: 1049
- `start20_avg_basket`: 159.85
- `start20_discount_total`: 28260.24
- `start20_repeat_60d_pct`: 17.06

## What moves the answer

- **addon** moves `hi10_avg_basket` from 145.13 (true) to 145.85 (if believed), `start20_avg_basket` from 159.85 (true) to 160.71 (if believed)
  Orders in this store that carry it (first 1): #8756
- **store_time** moves `hi10_new_customers` from 1228 (true) to 1227 (if believed), `hi10_avg_basket` from 145.13 (true) to 145.11 (if believed), `hi10_discount_total` from 29665.95 (true) to 29646.55 (if believed), `hi10_repeat_60d_pct` from 17.51 (true) to 17.6 (if believed), `start20_new_customers` from 1049 (true) to 1052 (if believed), `start20_avg_basket` from 159.85 (true) to 159.73 (if believed), `start20_discount_total` from 28260.24 (true) to 28359.24 (if believed), `start20_repeat_60d_pct` from 17.06 (true) to 17.11 (if believed)
- **cancel_refund** moves `hi10_new_customers` from 1228 (true) to 1231 (if believed), `hi10_avg_basket` from 145.13 (true) to 144.63 (if believed), `hi10_discount_total` from 29665.95 (true) to 29539.42 (if believed), `hi10_repeat_60d_pct` from 17.51 (true) to 17.47 (if believed), `start20_new_customers` from 1049 (true) to 1051 (if believed), `start20_avg_basket` from 159.85 (true) to 160.11 (if believed), `start20_discount_total` from 28260.24 (true) to 28300.24 (if believed), `start20_repeat_60d_pct` from 17.06 (true) to 17.03 (if believed)
  Orders in this store that carry it (first 12): #4884, #6024, #6303, #6826, #9857, #11011, #12377, #12384, #14462, #15548, #15899, #15940
- **paid_status** moves `hi10_repeat_60d_pct` from 17.51 (true) to 17.92 (if believed), `start20_repeat_60d_pct` from 17.06 (true) to 17.45 (if believed)
  Orders in this store that carry it (first 12): #5394, #5898, #6169, #6935, #7000, #7129, #8395, #8697, #8862, #8981, #9263, #9973

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

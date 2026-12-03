# Solution note: d1017_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello20_new_customers`: 933
- `hello20_avg_basket`: 468.7
- `hello20_discount_total`: 169115.92
- `hello20_repeat_60d_pct`: 18.11
- `first10_new_customers`: 924
- `first10_avg_basket`: 564.29
- `first10_discount_total`: 61773.09
- `first10_repeat_60d_pct`: 17.64

## What moves the answer

- **addon** moves `hello20_avg_basket` from 468.7 (true) to 469.37 (if believed), `first10_avg_basket` from 564.29 (true) to 564.86 (if believed)
- **store_time** moves `hello20_new_customers` from 933 (true) to 932 (if believed), `hello20_avg_basket` from 468.7 (true) to 469.69 (if believed), `hello20_discount_total` from 169115.92 (true) to 169227.52 (if believed), `hello20_repeat_60d_pct` from 18.11 (true) to 18.03 (if believed), `first10_new_customers` from 924 (true) to 925 (if believed), `first10_avg_basket` from 564.29 (true) to 565.81 (if believed), `first10_discount_total` from 61773.09 (true) to 61783.09 (if believed), `first10_repeat_60d_pct` from 17.64 (true) to 17.84 (if believed)
- **cancel_refund** moves `hello20_new_customers` from 933 (true) to 934 (if believed), `hello20_avg_basket` from 468.7 (true) to 468.32 (if believed), `hello20_discount_total` from 169115.92 (true) to 169160.38 (if believed), `hello20_repeat_60d_pct` from 18.11 (true) to 18.09 (if believed), `first10_new_customers` from 924 (true) to 925 (if believed), `first10_avg_basket` from 564.29 (true) to 563.83 (if believed), `first10_discount_total` from 61773.09 (true) to 61848.19 (if believed), `first10_repeat_60d_pct` from 17.64 (true) to 17.62 (if believed)
  Orders in this store that carry it (first 8): AC-8029, AC-8813, AC-11632, AC-15310, AC-21542, AC-22920, AC-27639, AC-28033
- **no_feed** moves `hello20_new_customers` from 933 (true) to 918 (if believed), `hello20_avg_basket` from 468.7 (true) to 470.88 (if believed), `hello20_discount_total` from 169115.92 (true) to 166978.58 (if believed), `hello20_repeat_60d_pct` from 18.11 (true) to 17.65 (if believed), `first10_new_customers` from 924 (true) to 894 (if believed), `first10_avg_basket` from 564.29 (true) to 569.48 (if believed), `first10_discount_total` from 61773.09 (true) to 60221.46 (if believed), `first10_repeat_60d_pct` from 17.64 (true) to 17.34 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `hello20_repeat_60d_pct` from 18.11 (true) to 20.36 (if believed), `first10_repeat_60d_pct` from 17.64 (true) to 19.26 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

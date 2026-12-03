# Solution note: d1032_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello10_new_customers`: 708
- `hello10_avg_basket`: 87.43
- `hello10_discount_total`: 12716.86
- `hello10_repeat_60d_pct`: 18.08
- `hi20_new_customers`: 512
- `hi20_avg_basket`: 106.82
- `hi20_discount_total`: 15182.96
- `hi20_repeat_60d_pct`: 16.41

## What moves the answer

- **addon** moves `hello10_avg_basket` from 87.43 (true) to 88.26 (if believed), `hi20_avg_basket` from 106.82 (true) to 107.3 (if believed)
  Orders in this store that carry it (first 1): #12764
- **store_time** moves `hello10_new_customers` from 708 (true) to 706 (if believed), `hello10_avg_basket` from 87.43 (true) to 87.45 (if believed), `hello10_discount_total` from 12716.86 (true) to 12745.25 (if believed), `hello10_repeat_60d_pct` from 18.08 (true) to 18.13 (if believed), `hi20_new_customers` from 512 (true) to 513 (if believed), `hi20_avg_basket` from 106.82 (true) to 106.51 (if believed), `hi20_discount_total` from 15182.96 (true) to 15202.96 (if believed), `hi20_repeat_60d_pct` from 16.41 (true) to 16.37 (if believed)
- **no_feed** moves `hello10_new_customers` from 708 (true) to 707 (if believed), `hello10_avg_basket` from 87.43 (true) to 87.48 (if believed), `hello10_discount_total` from 12716.86 (true) to 12711.46 (if believed), `hello10_repeat_60d_pct` from 18.08 (true) to 17.96 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

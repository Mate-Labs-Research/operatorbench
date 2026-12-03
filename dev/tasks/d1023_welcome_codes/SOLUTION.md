# Solution note: d1023_welcome_codes

Family: welcome_codes (customers). Draw: natural.

## Answer

- `hello10_new_customers`: 1644
- `hello10_avg_basket`: 73.03
- `hello10_discount_total`: 20557.41
- `hello10_repeat_60d_pct`: 14.72
- `newbie10_new_customers`: 1139
- `newbie10_avg_basket`: 93.71
- `newbie10_discount_total`: 16383.4
- `newbie10_repeat_60d_pct`: 17.3

## What moves the answer

- **addon** moves `hello10_avg_basket` from 73.03 (true) to 73.24 (if believed), `hello10_discount_total` from 20557.41 (true) to 20573.41 (if believed), `newbie10_avg_basket` from 93.71 (true) to 93.95 (if believed), `newbie10_discount_total` from 16383.4 (true) to 16420.3 (if believed)
  Orders in this store that carry it (first 3): #8889, #11984, #18085
- **imported** moves `newbie10_new_customers` from 1139 (true) to 1138 (if believed), `newbie10_avg_basket` from 93.71 (true) to 93.69 (if believed), `newbie10_discount_total` from 16383.4 (true) to 16373.4 (if believed), `newbie10_repeat_60d_pct` from 17.3 (true) to 17.31 (if believed)
  Orders in this store that carry it (first 12): #5695, #5696, #5697, #5698, #5699, #5700, #5701, #5702, #5703, #5704, #5705, #5706
- **store_time** moves `hello10_new_customers` from 1644 (true) to 1646 (if believed), `hello10_avg_basket` from 73.03 (true) to 73.04 (if believed), `hello10_discount_total` from 20557.41 (true) to 20575.11 (if believed), `hello10_repeat_60d_pct` from 14.72 (true) to 14.7 (if believed), `newbie10_new_customers` from 1139 (true) to 1137 (if believed), `newbie10_avg_basket` from 93.71 (true) to 93.92 (if believed), `newbie10_discount_total` from 16383.4 (true) to 16363.4 (if believed), `newbie10_repeat_60d_pct` from 17.3 (true) to 17.24 (if believed)
- **cancel_refund** moves `hello10_new_customers` from 1644 (true) to 1646 (if believed), `hello10_avg_basket` from 73.03 (true) to 73.0 (if believed), `hello10_discount_total` from 20557.41 (true) to 20569.11 (if believed), `hello10_repeat_60d_pct` from 14.72 (true) to 14.7 (if believed), `newbie10_new_customers` from 1139 (true) to 1140 (if believed), `newbie10_avg_basket` from 93.71 (true) to 93.68 (if believed), `newbie10_discount_total` from 16383.4 (true) to 16393.4 (if believed), `newbie10_repeat_60d_pct` from 17.3 (true) to 17.28 (if believed)
  Orders in this store that carry it (first 8): #9361, #10670, #12516, #12569, #14828, #18291, #19205, #19987
- **paid_status** moves `hello10_repeat_60d_pct` from 14.72 (true) to 14.9 (if believed), `newbie10_repeat_60d_pct` from 17.3 (true) to 17.47 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

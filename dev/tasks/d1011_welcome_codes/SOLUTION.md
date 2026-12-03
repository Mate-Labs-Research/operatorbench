# Solution note: d1011_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi10_new_customers`: 644
- `hi10_avg_basket`: 58.01
- `hi10_discount_total`: 7657.47
- `hi10_repeat_60d_pct`: 20.34
- `first20_new_customers`: 130
- `first20_avg_basket`: 130.47
- `first20_discount_total`: 3914.8
- `first20_repeat_60d_pct`: 16.15

## What moves the answer

- **addon** moves `hi10_avg_basket` from 58.01 (true) to 58.53 (if believed), `first20_avg_basket` from 130.47 (true) to 130.81 (if believed)
- **store_time** moves `hi10_new_customers` from 644 (true) to 639 (if believed), `hi10_avg_basket` from 58.01 (true) to 57.97 (if believed), `hi10_discount_total` from 7657.47 (true) to 7622.89 (if believed), `hi10_repeat_60d_pct` from 20.34 (true) to 20.5 (if believed), `first20_new_customers` from 130 (true) to 131 (if believed), `first20_avg_basket` from 130.47 (true) to 130.18 (if believed), `first20_discount_total` from 3914.8 (true) to 3934.8 (if believed), `first20_repeat_60d_pct` from 16.15 (true) to 16.79 (if believed)
- **no_feed** moves `hi10_new_customers` from 644 (true) to 639 (if believed), `hi10_avg_basket` from 58.01 (true) to 58.0 (if believed), `hi10_discount_total` from 7657.47 (true) to 7593.35 (if believed), `first20_new_customers` from 130 (true) to 129 (if believed), `first20_avg_basket` from 130.47 (true) to 130.96 (if believed), `first20_discount_total` from 3914.8 (true) to 3879.54 (if believed), `first20_repeat_60d_pct` from 16.15 (true) to 15.5 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `hi10_repeat_60d_pct` from 20.34 (true) to 22.83 (if believed), `first20_repeat_60d_pct` from 16.15 (true) to 16.92 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

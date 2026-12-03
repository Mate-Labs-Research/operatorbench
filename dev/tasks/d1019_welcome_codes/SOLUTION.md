# Solution note: d1019_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi10_new_customers`: 372
- `hi10_avg_basket`: 185.25
- `hi10_discount_total`: 16950.6
- `hi10_repeat_60d_pct`: 16.94
- `newbie15_new_customers`: 352
- `newbie15_avg_basket`: 245.55
- `newbie15_discount_total`: 15597.84
- `newbie15_repeat_60d_pct`: 17.33

## What moves the answer

- **addon** moves `hi10_avg_basket` from 185.25 (true) to 185.96 (if believed), `newbie15_avg_basket` from 245.55 (true) to 246.34 (if believed)
- **store_time** moves `hi10_avg_basket` from 185.25 (true) to 186.43 (if believed), `hi10_discount_total` from 16950.6 (true) to 17244.58 (if believed), `hi10_repeat_60d_pct` from 16.94 (true) to 17.2 (if believed), `newbie15_avg_basket` from 245.55 (true) to 245.54 (if believed), `newbie15_discount_total` from 15597.84 (true) to 15609.68 (if believed)
- **cancel_refund** moves `hi10_new_customers` from 372 (true) to 377 (if believed), `hi10_avg_basket` from 185.25 (true) to 186.59 (if believed), `hi10_discount_total` from 16950.6 (true) to 17359.88 (if believed), `hi10_repeat_60d_pct` from 16.94 (true) to 16.98 (if believed), `newbie15_repeat_60d_pct` from 17.33 (true) to 17.9 (if believed)
  Orders in this store that carry it (first 12): #1626, #1835, #1973, #2224, #2317, #2469, #2667, #2698, #2707, #2924, #3114, #3150
- **paid_status** moves `hi10_repeat_60d_pct` from 16.94 (true) to 19.89 (if believed), `newbie15_repeat_60d_pct` from 17.33 (true) to 20.74 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

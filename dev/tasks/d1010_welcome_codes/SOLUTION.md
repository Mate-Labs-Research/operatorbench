# Solution note: d1010_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `first10_new_customers`: 434
- `first10_avg_basket`: 70.61
- `first10_discount_total`: 4299.13
- `first10_repeat_60d_pct`: 14.06
- `hello15_new_customers`: 195
- `hello15_avg_basket`: 95.26
- `hello15_discount_total`: 3229.76
- `hello15_repeat_60d_pct`: 10.77

## What moves the answer

- **store_time** moves `first10_new_customers` from 434 (true) to 432 (if believed), `first10_avg_basket` from 70.61 (true) to 70.75 (if believed), `first10_discount_total` from 4299.13 (true) to 4246.9 (if believed), `first10_repeat_60d_pct` from 14.06 (true) to 13.89 (if believed), `hello15_new_customers` from 195 (true) to 196 (if believed), `hello15_avg_basket` from 95.26 (true) to 95.07 (if believed), `hello15_discount_total` from 3229.76 (true) to 3244.76 (if believed), `hello15_repeat_60d_pct` from 10.77 (true) to 10.71 (if believed)
- **cancel_refund** moves `first10_new_customers` from 434 (true) to 435 (if believed), `first10_avg_basket` from 70.61 (true) to 70.52 (if believed), `first10_discount_total` from 4299.13 (true) to 4302.73 (if believed), `first10_repeat_60d_pct` from 14.06 (true) to 14.25 (if believed)
  Orders in this store that carry it (first 12): JUN7523, JUN8079, JUN8965, JUN9789, JUN10718, JUN11155, JUN12081, JUN15060, JUN17802, JUN17960, JUN18300, JUN19404
- **no_feed** moves `first10_new_customers` from 434 (true) to 433 (if believed), `first10_avg_basket` from 70.61 (true) to 70.7 (if believed), `first10_discount_total` from 4299.13 (true) to 4295.63 (if believed), `first10_repeat_60d_pct` from 14.06 (true) to 14.09 (if believed), `hello15_new_customers` from 195 (true) to 194 (if believed), `hello15_avg_basket` from 95.26 (true) to 95.48 (if believed), `hello15_discount_total` from 3229.76 (true) to 3214.76 (if believed), `hello15_repeat_60d_pct` from 10.77 (true) to 10.82 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `first10_repeat_60d_pct` from 14.06 (true) to 16.82 (if believed), `hello15_repeat_60d_pct` from 10.77 (true) to 13.33 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

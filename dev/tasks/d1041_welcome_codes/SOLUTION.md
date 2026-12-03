# Solution note: d1041_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `join10_new_customers`: 3390
- `join10_avg_basket`: 59.61
- `join10_discount_total`: 40774.27
- `join10_repeat_60d_pct`: 36.43
- `newbie15_new_customers`: 1879
- `newbie15_avg_basket`: 77.38
- `newbie15_discount_total`: 41838.92
- `newbie15_repeat_60d_pct`: 34.97

## What moves the answer

- **addon** moves `join10_avg_basket` from 59.61 (true) to 60.28 (if believed), `join10_discount_total` from 40774.27 (true) to 41182.39 (if believed), `newbie15_avg_basket` from 77.38 (true) to 78.27 (if believed), `newbie15_discount_total` from 41838.92 (true) to 42136.65 (if believed)
  Orders in this store that carry it (first 12): STU4234, STU4436, STU4627, STU5079, STU5385, STU5681, STU5961, STU8421, STU8911, STU9214, STU9501, STU9771
- **store_time** moves `join10_new_customers` from 3390 (true) to 3388 (if believed), `join10_avg_basket` from 59.61 (true) to 59.65 (if believed), `join10_discount_total` from 40774.27 (true) to 40807.68 (if believed), `join10_repeat_60d_pct` from 36.43 (true) to 36.48 (if believed), `newbie15_new_customers` from 1879 (true) to 1873 (if believed), `newbie15_avg_basket` from 77.38 (true) to 77.37 (if believed), `newbie15_discount_total` from 41838.92 (true) to 41738.65 (if believed), `newbie15_repeat_60d_pct` from 34.97 (true) to 34.92 (if believed)
- **cancel_refund** moves `join10_repeat_60d_pct` from 36.43 (true) to 36.46 (if believed)
  Orders in this store that carry it (first 2): STU7648, STU21270
- **no_feed** moves `join10_new_customers` from 3390 (true) to 3382 (if believed), `join10_avg_basket` from 59.61 (true) to 59.59 (if believed), `join10_discount_total` from 40774.27 (true) to 40665.18 (if believed), `join10_repeat_60d_pct` from 36.43 (true) to 36.4 (if believed), `newbie15_new_customers` from 1879 (true) to 1875 (if believed), `newbie15_avg_basket` from 77.38 (true) to 77.43 (if believed), `newbie15_discount_total` from 41838.92 (true) to 41778.92 (if believed), `newbie15_repeat_60d_pct` from 34.97 (true) to 34.83 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `join10_repeat_60d_pct` from 36.43 (true) to 36.9 (if believed), `newbie15_repeat_60d_pct` from 34.97 (true) to 35.44 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

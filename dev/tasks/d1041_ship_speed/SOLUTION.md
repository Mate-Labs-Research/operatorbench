# Solution note: d1041_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 4160
- `first_parcel_within_2_business_days_pct`: 99.47
- `not_fully_sent_by_cutoff`: 19

## What moves the answer

- **unscanned** moves `first_parcel_within_2_business_days_pct` from 99.47 (true) to 99.93 (if believed), `not_fully_sent_by_cutoff` from 19 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): STU4816, STU4837, STU4863, STU5190, STU5290, STU5653, STU5659, STU5876, STU6246, STU6515, STU6622, STU7015
- **store_time** moves `orders` from 4160 (true) to 4161 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 99.47 (true) to 85.31 (if believed), `not_fully_sent_by_cutoff` from 19 (true) to 608 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `orders` from 4160 (true) to 4214 (if believed), `first_parcel_within_2_business_days_pct` from 99.47 (true) to 99.48 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1010_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2593
- `first_parcel_within_3_business_days_pct`: 98.61
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2593 (true) to 2592 (if believed), `first_parcel_within_3_business_days_pct` from 98.61 (true) to 99.07 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.61 (true) to 45.28 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1651 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `orders` from 2593 (true) to 2676 (if believed), `first_parcel_within_3_business_days_pct` from 98.61 (true) to 98.62 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

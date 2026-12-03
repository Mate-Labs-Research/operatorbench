# Solution note: d1013_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 623
- `first_parcel_within_2_business_days_pct`: 80.1
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 623 (true) to 625 (if believed), `first_parcel_within_2_business_days_pct` from 80.1 (true) to 84.96 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 80.1 (true) to 79.61 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 4 (if believed)
  Orders in this store that carry it (first 12): #3768, #3992, #4182, #4421, #4553, #4572, #4717, #4751, #4764, #4964, #4973, #5023
- **paid_status** moves `orders` from 623 (true) to 625 (if believed), `first_parcel_within_2_business_days_pct` from 80.1 (true) to 80.16 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

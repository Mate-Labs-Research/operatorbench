# Solution note: d1031_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2352
- `first_parcel_within_3_business_days_pct`: 97.62
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2352 (true) to 2362 (if believed), `first_parcel_within_3_business_days_pct` from 97.62 (true) to 98.52 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 97.62 (true) to 82.23 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 370 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `orders` from 2352 (true) to 2458 (if believed), `first_parcel_within_3_business_days_pct` from 97.62 (true) to 97.64 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

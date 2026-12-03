# Solution note: d1032_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2696
- `first_parcel_within_3_business_days_pct`: 98.33
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2696 (true) to 2687 (if believed), `first_parcel_within_3_business_days_pct` from 98.33 (true) to 98.96 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.33 (true) to 80.49 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 495 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

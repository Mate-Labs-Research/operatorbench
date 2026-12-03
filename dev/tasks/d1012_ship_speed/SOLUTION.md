# Solution note: d1012_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2940
- `first_parcel_within_3_business_days_pct`: 99.12
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2940 (true) to 2921 (if believed), `first_parcel_within_3_business_days_pct` from 99.12 (true) to 99.45 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.12 (true) to 60.07 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1159 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `orders` from 2940 (true) to 3009 (if believed), `first_parcel_within_3_business_days_pct` from 99.12 (true) to 99.07 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

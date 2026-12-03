# Solution note: d1017_ship_speed

Family: ship_speed (operations). Draw: natural.

## Answer

- `orders`: 3420
- `first_parcel_within_3_business_days_pct`: 99.88
- `not_fully_sent_by_cutoff`: 4

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 99.88 (true) to 100.0 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): AC-4312, AC-4685, AC-4713, AC-5009, AC-5232, AC-6801, AC-8408, AC-9328, AC-9603, AC-10050, AC-10140, AC-10802
- **store_time** moves `orders` from 3420 (true) to 3419 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.88 (true) to 53.25 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 1829 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `orders` from 3420 (true) to 3508 (if believed), `first_parcel_within_3_business_days_pct` from 99.88 (true) to 99.89 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

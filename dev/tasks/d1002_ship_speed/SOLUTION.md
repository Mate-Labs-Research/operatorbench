# Solution note: d1002_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2946
- `first_parcel_within_2_business_days_pct`: 98.54
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2946 (true) to 2937 (if believed), `first_parcel_within_2_business_days_pct` from 98.54 (true) to 99.05 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 98.54 (true) to 96.13 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 74 (if believed)
  Orders in this store that carry it (first 12): #6882, #6891, #7003, #7049, #7052, #7078, #7119, #7125, #7184, #7194, #7309, #7498
- **paid_status** moves `orders` from 2946 (true) to 3238 (if believed), `first_parcel_within_2_business_days_pct` from 98.54 (true) to 98.58 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

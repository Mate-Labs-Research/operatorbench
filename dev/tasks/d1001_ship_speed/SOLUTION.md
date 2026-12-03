# Solution note: d1001_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2429
- `first_parcel_within_3_business_days_pct`: 99.55
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 99.55 (true) to 99.59 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #4145, #4772, #4835, #4850, #4893, #5015, #5045, #5069, #5317, #5342, #5571, #5622
- **store_time** moves `orders` from 2429 (true) to 2427 (if believed), `first_parcel_within_3_business_days_pct` from 99.55 (true) to 99.63 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.55 (true) to 98.93 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 16 (if believed)
  Orders in this store that carry it (first 12): #4172, #4289, #4383, #4754, #4808, #5012, #5067, #5175, #5273, #5295, #5411, #6099
- **paid_status** moves `orders` from 2429 (true) to 2436 (if believed)
  Orders in this store that carry it (first 12): #5394, #5898, #6169, #6935, #7000, #7129, #8395, #8697, #8862, #8981, #9263, #9973

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

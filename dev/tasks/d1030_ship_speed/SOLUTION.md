# Solution note: d1030_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2439
- `first_parcel_within_2_business_days_pct`: 44.03
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **store_time** moves `orders` from 2439 (true) to 2438 (if believed), `first_parcel_within_2_business_days_pct` from 44.03 (true) to 47.74 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 44.03 (true) to 13.2 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 1594 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `orders` from 2439 (true) to 2614 (if believed), `first_parcel_within_2_business_days_pct` from 44.03 (true) to 43.96 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1005_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2516
- `first_parcel_within_2_business_days_pct`: 98.45
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2516 (true) to 2520 (if believed), `first_parcel_within_2_business_days_pct` from 98.45 (true) to 99.37 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 98.45 (true) to 88.67 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 322 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `orders` from 2516 (true) to 2591 (if believed), `first_parcel_within_2_business_days_pct` from 98.45 (true) to 98.38 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

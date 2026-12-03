# Solution note: d1004_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2944
- `first_parcel_within_3_business_days_pct`: 92.93
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2944 (true) to 2947 (if believed), `first_parcel_within_3_business_days_pct` from 92.93 (true) to 94.3 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 92.93 (true) to 64.88 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1030 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `orders` from 2944 (true) to 2971 (if believed), `first_parcel_within_3_business_days_pct` from 92.93 (true) to 93.0 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

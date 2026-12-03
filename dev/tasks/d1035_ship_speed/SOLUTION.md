# Solution note: d1035_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2506
- `first_parcel_within_2_business_days_pct`: 96.61
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2506 (true) to 2507 (if believed), `first_parcel_within_2_business_days_pct` from 96.61 (true) to 97.45 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 96.61 (true) to 53.95 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1180 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `orders` from 2506 (true) to 2544 (if believed), `first_parcel_within_2_business_days_pct` from 96.61 (true) to 96.66 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

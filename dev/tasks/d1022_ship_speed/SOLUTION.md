# Solution note: d1022_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2750
- `first_parcel_within_2_business_days_pct`: 90.18
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2750 (true) to 2736 (if believed), `first_parcel_within_2_business_days_pct` from 90.18 (true) to 93.53 (if believed)
- **test_flag** moves `orders` from 2750 (true) to 2752 (if believed), `first_parcel_within_2_business_days_pct` from 90.18 (true) to 90.19 (if believed)
  Orders in this store that carry it (first 12): #1505, #1676, #2131, #3534, #4255, #4787, #5335, #5856, #6304, #6688, #6810, #7605
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 90.18 (true) to 80.07 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 297 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `orders` from 2750 (true) to 2838 (if believed), `first_parcel_within_2_business_days_pct` from 90.18 (true) to 90.24 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1026_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2251
- `first_parcel_within_2_business_days_pct`: 97.73
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **typed_payment** moves `orders` from 2251 (true) to 2252 (if believed), `first_parcel_within_2_business_days_pct` from 97.73 (true) to 97.74 (if believed)
  Orders in this store that carry it (first 5): MS-8026, MS-12778, MS-15043, MS-17296, MS-18991
- **unscanned** moves `first_parcel_within_2_business_days_pct` from 97.73 (true) to 97.78 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 7): MS-7618, MS-12147, MS-14615, MS-16792, MS-17190, MS-18391, MS-20151
- **store_time** moves `orders` from 2251 (true) to 2255 (if believed), `first_parcel_within_2_business_days_pct` from 97.73 (true) to 98.89 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 97.73 (true) to 82.36 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 394 (if believed)
  Orders in this store that carry it (first 12): MS-5937, MS-5938, MS-5939, MS-6043, MS-7242, MS-7253, MS-7259, MS-7266, MS-7268, MS-7269, MS-7289, MS-7296
- **paid_status** moves `orders` from 2251 (true) to 2275 (if believed), `first_parcel_within_2_business_days_pct` from 97.73 (true) to 97.71 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1021_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 1275
- `first_parcel_within_2_business_days_pct`: 84.24
- `not_fully_sent_by_cutoff`: 4

## What moves the answer

- **unscanned** moves `first_parcel_within_2_business_days_pct` from 84.24 (true) to 84.55 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #6257, #6831, #8516, #9277, #10430, #11346, #12260, #13218, #13852, #14787, #14921, #15464
- **store_time** moves `orders` from 1275 (true) to 1271 (if believed), `first_parcel_within_2_business_days_pct` from 84.24 (true) to 85.13 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 84.24 (true) to 77.18 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 131 (if believed)
  Orders in this store that carry it (first 12): #6138, #6196, #6199, #6203, #6208, #6229, #6230, #6306, #6307, #6325, #6341, #6345
- **paid_status** moves `orders` from 1275 (true) to 1492 (if believed), `first_parcel_within_2_business_days_pct` from 84.24 (true) to 83.65 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

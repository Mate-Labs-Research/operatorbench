# Solution note: d1015_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2006
- `first_parcel_within_3_business_days_pct`: 99.8
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2006 (true) to 2008 (if believed), `first_parcel_within_3_business_days_pct` from 99.8 (true) to 99.85 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.8 (true) to 17.65 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1707 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `orders` from 2006 (true) to 2012 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

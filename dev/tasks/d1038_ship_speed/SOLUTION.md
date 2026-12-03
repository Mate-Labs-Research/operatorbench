# Solution note: d1038_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 1368
- `first_parcel_within_3_business_days_pct`: 99.49
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 1368 (true) to 1358 (if believed), `first_parcel_within_3_business_days_pct` from 99.49 (true) to 99.56 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.49 (true) to 65.79 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 531 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `orders` from 1368 (true) to 1814 (if believed), `first_parcel_within_3_business_days_pct` from 99.49 (true) to 99.5 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

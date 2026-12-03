# Solution note: d1003_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 1846
- `first_parcel_within_3_business_days_pct`: 98.43
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 1846 (true) to 1844 (if believed), `first_parcel_within_3_business_days_pct` from 98.43 (true) to 98.64 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.43 (true) to 97.45 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 18 (if believed)
  Orders in this store that carry it (first 12): #NW8885, #NW9050, #NW9106, #NW9185, #NW9327, #NW9712, #NW9818, #NW9946, #NW10030, #NW10107, #NW10794, #NW10859
- **paid_status** moves `orders` from 1846 (true) to 2054 (if believed), `first_parcel_within_3_business_days_pct` from 98.43 (true) to 98.39 (if believed)
  Orders in this store that carry it (first 12): #NW8996, #NW9004, #NW9024, #NW9087, #NW9100, #NW9123, #NW9247, #NW9322, #NW9336, #NW9355, #NW9421, #NW9422

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

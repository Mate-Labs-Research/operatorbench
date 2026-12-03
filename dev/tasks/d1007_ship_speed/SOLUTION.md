# Solution note: d1007_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 3163
- `first_parcel_within_2_business_days_pct`: 96.87
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 3163 (true) to 3153 (if believed), `first_parcel_within_2_business_days_pct` from 96.87 (true) to 98.48 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 96.87 (true) to 96.59 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 9 (if believed)
  Orders in this store that carry it (first 12): #1858, #2116, #3549, #3957, #4174, #4221, #4437, #5653, #6882, #7973, #9362, #9556
- **paid_status** moves `orders` from 3163 (true) to 3320 (if believed), `first_parcel_within_2_business_days_pct` from 96.87 (true) to 96.93 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

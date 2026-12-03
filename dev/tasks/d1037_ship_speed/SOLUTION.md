# Solution note: d1037_ship_speed

Family: ship_speed (operations). Draw: natural.

## Answer

- `orders`: 2569
- `first_parcel_within_3_business_days_pct`: 98.33
- `not_fully_sent_by_cutoff`: 7

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 98.33 (true) to 98.6 (if believed), `not_fully_sent_by_cutoff` from 7 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): WS-5319, WS-5464, WS-5491, WS-5494, WS-5619, WS-5630, WS-5710, WS-5713, WS-5831, WS-5859, WS-5867, WS-6075
- **store_time** moves `orders` from 2569 (true) to 2560 (if believed), `first_parcel_within_3_business_days_pct` from 98.33 (true) to 98.44 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.33 (true) to 96.73 (if believed), `not_fully_sent_by_cutoff` from 7 (true) to 49 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `orders` from 2569 (true) to 2672 (if believed), `first_parcel_within_3_business_days_pct` from 98.33 (true) to 98.39 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

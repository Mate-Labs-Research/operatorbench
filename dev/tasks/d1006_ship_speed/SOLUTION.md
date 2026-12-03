# Solution note: d1006_ship_speed

Family: ship_speed (operations). Draw: natural.

## Answer

- `orders`: 2692
- `first_parcel_within_3_business_days_pct`: 95.47
- `not_fully_sent_by_cutoff`: 17

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 95.47 (true) to 96.06 (if believed), `not_fully_sent_by_cutoff` from 17 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #6620, #6763, #6773, #6866, #7229, #7287, #7489, #7554, #7676, #7863, #7879, #7958
- **store_time** moves `orders` from 2692 (true) to 2676 (if believed), `first_parcel_within_3_business_days_pct` from 95.47 (true) to 96.45 (if believed), `not_fully_sent_by_cutoff` from 17 (true) to 18 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 95.47 (true) to 63.15 (if believed), `not_fully_sent_by_cutoff` from 17 (true) to 1194 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `orders` from 2692 (true) to 2768 (if believed), `first_parcel_within_3_business_days_pct` from 95.47 (true) to 95.56 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

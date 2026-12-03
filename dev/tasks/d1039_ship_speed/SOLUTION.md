# Solution note: d1039_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 1486
- `first_parcel_within_3_business_days_pct`: 96.5
- `not_fully_sent_by_cutoff`: 2

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 96.5 (true) to 96.64 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #7206, #7418, #7456, #8070, #8304, #8665, #9025, #10182, #11381, #11658, #14934, #18090
- **store_time** moves `orders` from 1486 (true) to 1479 (if believed), `first_parcel_within_3_business_days_pct` from 96.5 (true) to 97.23 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 96.5 (true) to 94.62 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 37 (if believed)
  Orders in this store that carry it (first 12): #7056, #7073, #7093, #7273, #7402, #7445, #7451, #7458, #7508, #7577, #7591, #7643
- **paid_status** moves `orders` from 1486 (true) to 1592 (if believed), `first_parcel_within_3_business_days_pct` from 96.5 (true) to 96.55 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

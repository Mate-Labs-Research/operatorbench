# Solution note: d1027_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 529
- `first_parcel_within_3_business_days_pct`: 100.0
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 529 (true) to 525 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 100.0 (true) to 78.64 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 130 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `orders` from 529 (true) to 540 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

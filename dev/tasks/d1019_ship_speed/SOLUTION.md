# Solution note: d1019_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 267
- `first_parcel_within_3_business_days_pct`: 99.25
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 267 (true) to 270 (if believed), `first_parcel_within_3_business_days_pct` from 99.25 (true) to 99.63 (if believed)
- **no_feed** moves `not_fully_sent_by_cutoff` from 0 (true) to 1 (if believed)
  Orders in this store that carry it (first 12): #1518, #1636, #1654, #1722, #1751, #1946, #2010, #2011, #2133, #2357, #2656, #2723
- **paid_status** moves `orders` from 267 (true) to 312 (if believed), `first_parcel_within_3_business_days_pct` from 99.25 (true) to 99.36 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

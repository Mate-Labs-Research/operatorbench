# Solution note: d1016_ship_speed

Family: ship_speed (operations). Draw: natural.

## Answer

- `orders`: 2112
- `first_parcel_within_2_business_days_pct`: 99.05
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2112 (true) to 2105 (if believed), `first_parcel_within_2_business_days_pct` from 99.05 (true) to 99.62 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 99.05 (true) to 29.31 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1563 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `orders` from 2112 (true) to 2418 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

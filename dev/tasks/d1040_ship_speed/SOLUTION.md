# Solution note: d1040_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 418
- `first_parcel_within_3_business_days_pct`: 98.8
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 418 (true) to 419 (if believed), `first_parcel_within_3_business_days_pct` from 98.8 (true) to 99.28 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.8 (true) to 96.89 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 11 (if believed)
  Orders in this store that carry it (first 12): 9200, 9246, 9247, 9310, 9340, 9360, 9515, 9538, 9605, 9620, 9656, 9803

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

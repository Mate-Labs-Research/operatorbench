# Solution note: d1036_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2797
- `first_parcel_within_3_business_days_pct`: 93.96
- `not_fully_sent_by_cutoff`: 2

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 93.96 (true) to 94.03 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): CC3710, CC4329, CC5947, CC6068, CC6555, CC7200, CC7279, CC7667, CC8293, CC8453, CC9027, CC9400
- **store_time** moves `orders` from 2797 (true) to 2796 (if believed), `first_parcel_within_3_business_days_pct` from 93.96 (true) to 94.78 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 93.96 (true) to 92.96 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 33 (if believed)
  Orders in this store that carry it (first 12): CC3692, CC3810, CC4144, CC4171, CC4460, CC4474, CC4496, CC4506, CC4693, CC4717, CC4883, CC5063
- **paid_status** moves `orders` from 2797 (true) to 2817 (if believed), `first_parcel_within_3_business_days_pct` from 93.96 (true) to 94.0 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4476, CC5142, CC5448, CC5912, CC6048, CC6051, CC6924, CC7233, CC7424, CC7497

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

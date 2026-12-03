# Solution note: d1008_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2162
- `first_parcel_within_3_business_days_pct`: 99.49
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 99.49 (true) to 99.54 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 9): #14845, #16223, #17132, #19039, #19190, #20048, #20532, #23078, #23408
- **imported** moves `orders` from 2162 (true) to 2163 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `orders` from 2162 (true) to 2146 (if believed), `first_parcel_within_3_business_days_pct` from 99.49 (true) to 99.67 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 99.49 (true) to 98.89 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 14 (if believed)
  Orders in this store that carry it (first 12): #9598, #9615, #9685, #9804, #10036, #10574, #10806, #10953, #12169, #12733, #12870, #13019
- **paid_status** moves `orders` from 2162 (true) to 2182 (if believed), `first_parcel_within_3_business_days_pct` from 99.49 (true) to 99.5 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1029_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 1296
- `first_parcel_within_3_business_days_pct`: 97.99
- `not_fully_sent_by_cutoff`: 3

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 97.99 (true) to 98.07 (if believed), `not_fully_sent_by_cutoff` from 3 (true) to 1 (if believed)
  Orders in this store that carry it (first 12): #9788, #10101, #10149, #10162, #10241, #10280, #10506, #10558, #10643, #10827, #11101, #11227
- **false_fulfillment** moves `not_fully_sent_by_cutoff` from 3 (true) to 2 (if believed)
  Orders in this store that carry it (first 12): #9758, #9802, #10247, #14109, #15600, #15704, #16151, #17268, #17416, #20732, #21580, #22277
- **store_time** moves `orders` from 1296 (true) to 1294 (if believed), `first_parcel_within_3_business_days_pct` from 97.99 (true) to 98.61 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 97.99 (true) to 86.34 (if believed), `not_fully_sent_by_cutoff` from 3 (true) to 157 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `orders` from 1296 (true) to 1343 (if believed), `first_parcel_within_3_business_days_pct` from 97.99 (true) to 97.92 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

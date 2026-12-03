# Solution note: d1011_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2383
- `first_parcel_within_2_business_days_pct`: 21.32
- `not_fully_sent_by_cutoff`: 18

## What moves the answer

- **unscanned** moves `first_parcel_within_2_business_days_pct` from 21.32 (true) to 21.4 (if believed), `not_fully_sent_by_cutoff` from 18 (true) to 11 (if believed)
  Orders in this store that carry it (first 12): #1409, #1954, #2109, #3094, #3783, #3790, #3879, #4473, #4594, #4724, #5718, #5931
- **imported** moves `orders` from 2383 (true) to 2384 (if believed), `first_parcel_within_2_business_days_pct` from 21.32 (true) to 21.31 (if believed)
  Orders in this store that carry it (first 12): #2593, #5867, #6112, #6963, #7551, #7579, #8638, #9751, #11858, #12828, #14581, #14847
- **store_time** moves `orders` from 2383 (true) to 2390 (if believed), `first_parcel_within_2_business_days_pct` from 21.32 (true) to 27.03 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 21.32 (true) to 20.65 (if believed), `not_fully_sent_by_cutoff` from 18 (true) to 132 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `orders` from 2383 (true) to 2722 (if believed), `first_parcel_within_2_business_days_pct` from 21.32 (true) to 21.57 (if believed), `not_fully_sent_by_cutoff` from 18 (true) to 19 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

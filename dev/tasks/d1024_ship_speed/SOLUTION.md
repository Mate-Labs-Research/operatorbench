# Solution note: d1024_ship_speed

Family: ship_speed (operations). Draw: natural.

## Answer

- `orders`: 695
- `first_parcel_within_3_business_days_pct`: 100.0
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **false_fulfillment** moves `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 3): #5358, #5547, #5686
- **store_time** moves `orders` from 695 (true) to 700 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 100.0 (true) to 88.63 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 80 (if believed)
  Orders in this store that carry it (first 12): #4196, #4212, #4215, #4220, #4226, #4227, #4240, #4244, #4250, #4265, #4266, #4267
- **paid_status** moves `orders` from 695 (true) to 714 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

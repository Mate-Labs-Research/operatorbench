# Solution note: d1018_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 885
- `first_parcel_within_2_business_days_pct`: 62.37
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **unscanned** moves `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #4511, #4757, #7147, #7183, #7980, #8105, #8494, #9138, #9923, #10159, #10366, #10381
- **store_time** moves `orders` from 885 (true) to 886 (if believed), `first_parcel_within_2_business_days_pct` from 62.37 (true) to 66.48 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 62.37 (true) to 36.84 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 354 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `orders` from 885 (true) to 921 (if believed), `first_parcel_within_2_business_days_pct` from 62.37 (true) to 62.98 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

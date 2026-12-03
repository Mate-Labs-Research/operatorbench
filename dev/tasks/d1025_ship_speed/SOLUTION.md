# Solution note: d1025_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2476
- `first_parcel_within_3_business_days_pct`: 96.93
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2476 (true) to 2465 (if believed), `first_parcel_within_3_business_days_pct` from 96.93 (true) to 97.53 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 96.93 (true) to 49.76 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1237 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089
- **paid_status** moves `orders` from 2476 (true) to 2483 (if believed), `first_parcel_within_3_business_days_pct` from 96.93 (true) to 96.94 (if believed)
  Orders in this store that carry it (first 12): #9126, #9683, #9875, #9877, #9941, #10239, #11260, #11386, #11391, #11693, #12196, #12872

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

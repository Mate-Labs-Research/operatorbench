# Solution note: d1028_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2696
- `first_parcel_within_3_business_days_pct`: 96.48
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **false_fulfillment** moves `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 7): #PW3470, #PW5882, #PW7739, #PW11318, #PW16317, #PW17825, #PW18942
- **store_time** moves `orders` from 2696 (true) to 2703 (if believed), `first_parcel_within_3_business_days_pct` from 96.48 (true) to 96.78 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 96.48 (true) to 91.25 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 149 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596
- **paid_status** moves `orders` from 2696 (true) to 2703 (if believed), `first_parcel_within_3_business_days_pct` from 96.48 (true) to 96.49 (if believed)
  Orders in this store that carry it (first 12): #PW3331, #PW3549, #PW4151, #PW4229, #PW5802, #PW6001, #PW6366, #PW7482, #PW7522, #PW8872, #PW9445, #PW9864

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

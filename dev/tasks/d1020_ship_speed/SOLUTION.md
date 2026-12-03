# Solution note: d1020_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2179
- `first_parcel_within_2_business_days_pct`: 95.82
- `not_fully_sent_by_cutoff`: 2

## What moves the answer

- **unscanned** moves `first_parcel_within_2_business_days_pct` from 95.82 (true) to 95.92 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #6207, #7499, #7630, #7844, #8465, #8650, #8996, #10678, #12466, #14063, #17549, #17770
- **store_time** moves `orders` from 2179 (true) to 2164 (if believed), `first_parcel_within_2_business_days_pct` from 95.82 (true) to 97.18 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 95.82 (true) to 95.78 (if believed), `not_fully_sent_by_cutoff` from 2 (true) to 3 (if believed)
  Orders in this store that carry it (first 12): #4041, #4151, #4943, #8127, #9925, #14696, #14959, #16241, #16545, #19278, #20649, #21751
- **paid_status** moves `orders` from 2179 (true) to 2231 (if believed), `first_parcel_within_2_business_days_pct` from 95.82 (true) to 95.83 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

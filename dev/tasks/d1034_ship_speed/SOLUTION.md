# Solution note: d1034_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 3749
- `first_parcel_within_3_business_days_pct`: 94.8
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 3749 (true) to 3743 (if believed), `first_parcel_within_3_business_days_pct` from 94.8 (true) to 95.83 (if believed)
- **test_flag** moves `orders` from 3749 (true) to 3750 (if believed), `first_parcel_within_3_business_days_pct` from 94.8 (true) to 94.77 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 1 (if believed)
  Orders in this store that carry it (first 12): #7921, #7924, #8191, #8363, #10533, #11895, #11971, #15178, #15601, #16336, #18044, #18239
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 94.8 (true) to 92.74 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 80 (if believed)
  Orders in this store that carry it (first 12): #6828, #6843, #6862, #6863, #6903, #6911, #6961, #6996, #7005, #7020, #7027, #7064

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1009_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2049
- `first_parcel_within_2_business_days_pct`: 93.22
- `not_fully_sent_by_cutoff`: 0

## What moves the answer

- **store_time** moves `orders` from 2049 (true) to 2041 (if believed), `first_parcel_within_2_business_days_pct` from 93.22 (true) to 94.32 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 93.22 (true) to 92.92 (if believed), `not_fully_sent_by_cutoff` from 0 (true) to 6 (if believed)
  Orders in this store that carry it (first 12): CG8122-D2C, CG8772-D2C, CG8846-D2C, CG9629-D2C, CG13023-D2C, CG13555-D2C, CG13966-D2C, CG14675-D2C, CG15589-D2C, CG15843-D2C, CG16179-D2C, CG16320-D2C
- **paid_status** moves `orders` from 2049 (true) to 2076 (if believed), `first_parcel_within_2_business_days_pct` from 93.22 (true) to 93.21 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

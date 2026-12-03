# Solution note: d1033_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2856
- `first_parcel_within_3_business_days_pct`: 98.7
- `not_fully_sent_by_cutoff`: 4

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 98.7 (true) to 98.84 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 0 (if believed)
  Orders in this store that carry it (first 12): #SC4973, #SC4987, #SC5115, #SC5165, #SC5297, #SC5356, #SC5454, #SC5523, #SC5564, #SC5880, #SC5980, #SC6160
- **store_time** moves `orders` from 2856 (true) to 2855 (if believed), `first_parcel_within_3_business_days_pct` from 98.7 (true) to 99.09 (if believed)
- **test_flag** moves `orders` from 2856 (true) to 2857 (if believed), `first_parcel_within_3_business_days_pct` from 98.7 (true) to 98.67 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 5 (if believed)
  Orders in this store that carry it (first 12): #SC5554, #SC5610, #SC5648, #SC6109, #SC7232, #SC8247, #SC8379, #SC9284, #SC9601, #SC10599, #SC10605, #SC11303
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 98.7 (true) to 97.2 (if believed), `not_fully_sent_by_cutoff` from 4 (true) to 67 (if believed)
  Orders in this store that carry it (first 12): #SC4971, #SC5192, #SC5226, #SC5279, #SC5320, #SC5521, #SC5628, #SC5644, #SC5664, #SC5742, #SC5799, #SC5846
- **paid_status** moves `orders` from 2856 (true) to 2884 (if believed), `first_parcel_within_3_business_days_pct` from 98.7 (true) to 98.72 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

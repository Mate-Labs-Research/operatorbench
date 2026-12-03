# Solution note: d1014_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2041
- `first_parcel_within_2_business_days_pct`: 96.47
- `not_fully_sent_by_cutoff`: 1

## What moves the answer

- **false_fulfillment** moves `not_fully_sent_by_cutoff` from 1 (true) to 0 (if believed)
  Orders in this store that carry it (first 2): #8420, #16508
- **store_time** moves `orders` from 2041 (true) to 2036 (if believed), `first_parcel_within_2_business_days_pct` from 96.47 (true) to 97.79 (if believed)
- **no_feed** moves `first_parcel_within_2_business_days_pct` from 96.47 (true) to 27.34 (if believed), `not_fully_sent_by_cutoff` from 1 (true) to 1563 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `orders` from 2041 (true) to 2135 (if believed), `first_parcel_within_2_business_days_pct` from 96.47 (true) to 96.49 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

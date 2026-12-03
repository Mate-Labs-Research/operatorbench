# Solution note: d1023_ship_speed

Family: ship_speed (operations). Draw: adversarial.

## Answer

- `orders`: 2568
- `first_parcel_within_3_business_days_pct`: 87.89
- `not_fully_sent_by_cutoff`: 5

## What moves the answer

- **unscanned** moves `first_parcel_within_3_business_days_pct` from 87.89 (true) to 88.01 (if believed), `not_fully_sent_by_cutoff` from 5 (true) to 2 (if believed)
  Orders in this store that carry it (first 12): #8732, #10356, #10844, #11209, #11725, #12284, #12607, #13066, #13197, #13853, #14885, #15170
- **false_fulfillment** moves `not_fully_sent_by_cutoff` from 5 (true) to 3 (if believed)
  Orders in this store that carry it (first 12): #8900, #9739, #10518, #12920, #13984, #15471, #15782, #16081, #17437, #20653, #22075, #23570
- **store_time** moves `orders` from 2568 (true) to 2570 (if believed), `first_parcel_within_3_business_days_pct` from 87.89 (true) to 88.87 (if believed)
- **no_feed** moves `first_parcel_within_3_business_days_pct` from 87.89 (true) to 87.81 (if believed), `not_fully_sent_by_cutoff` from 5 (true) to 8 (if believed)
  Orders in this store that carry it (first 12): #8915, #9415, #11263, #13951, #14155, #14864, #16175, #16202, #16870, #18040, #18740, #19037
- **paid_status** moves `orders` from 2568 (true) to 2571 (if believed), `first_parcel_within_3_business_days_pct` from 87.89 (true) to 87.9 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

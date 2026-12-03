# Solution note: d1014_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 4282
- `gross_sales`: 756427.24
- `discounts`: 126809.71
- `returns`: 10804.88
- `net_sales`: 618812.65
- `shipping`: 21771.15
- `gift_card_sales`: 1600.0

## What moves the answer

- **store_time** moves `orders` from 4282 (true) to 4275 (if believed), `gross_sales` from 756427.24 (true) to 753318.86 (if believed), `discounts` from 126809.71 (true) to 125240.86 (if believed), `returns` from 10804.88 (true) to 10695.33 (if believed), `net_sales` from 618812.65 (true) to 617382.67 (if believed), `shipping` from 21771.15 (true) to 21757.44 (if believed)
- **cancel_refund** moves `orders` from 4282 (true) to 4284 (if believed), `gross_sales` from 756427.24 (true) to 756855.26 (if believed), `discounts` from 126809.71 (true) to 126874.38 (if believed), `returns` from 10804.88 (true) to 11168.23 (if believed)
  Orders in this store that carry it (first 12): #1542, #2062, #4403, #4613, #4721, #4933, #6741, #7638, #7887, #8278, #9943, #10017
- **kept_refund** moves `returns` from 10804.88 (true) to 11752.21 (if believed), `net_sales` from 618812.65 (true) to 617865.32 (if believed)
  Orders in this store that carry it (first 12): #1507, #1896, #2622, #3252, #3375, #3411, #3493, #4375, #4994, #5896, #6347, #6426
- **return_status** moves `returns` from 10804.88 (true) to 11650.2 (if believed), `net_sales` from 618812.65 (true) to 617967.33 (if believed)
  Orders in this store that carry it (first 12): #1507, #1896, #2622, #3252, #3375, #3411, #3493, #4375, #4994, #5896, #6152, #6213
- **no_feed** moves `orders` from 4282 (true) to 4271 (if believed), `gross_sales` from 756427.24 (true) to 755267.76 (if believed), `discounts` from 126809.71 (true) to 126675.5 (if believed), `returns` from 10804.88 (true) to 6457.63 (if believed), `net_sales` from 618812.65 (true) to 622134.63 (if believed), `shipping` from 21771.15 (true) to 21680.05 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `orders` from 4282 (true) to 4793 (if believed), `gross_sales` from 756427.24 (true) to 813472.36 (if believed), `discounts` from 126809.71 (true) to 183854.83 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405
- **shipping_basis** moves `shipping` from 21771.15 (true) to 21789.89 (if believed)
  Orders in this store that carry it (first 3): #5318, #12872, #22133

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

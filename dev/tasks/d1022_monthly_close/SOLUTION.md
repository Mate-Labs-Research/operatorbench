# Solution note: d1022_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2984
- `gross_sales`: 117076.52
- `discounts`: 14018.17
- `returns`: 1440.92
- `net_sales`: 101617.43
- `shipping`: 26700.89
- `gift_card_sales`: 2475.0

## What moves the answer

- **typed_payment** moves `orders` from 2984 (true) to 2985 (if believed), `gross_sales` from 117076.52 (true) to 117094.52 (if believed), `net_sales` from 101617.43 (true) to 101635.43 (if believed)
  Orders in this store that carry it (first 11): #5856, #6810, #7640, #7885, #10523, #11192, #11930, #15584, #16315, #16413, #21921
- **store_time** moves `orders` from 2984 (true) to 2998 (if believed), `gross_sales` from 117076.52 (true) to 117436.82 (if believed), `discounts` from 14018.17 (true) to 14042.82 (if believed), `net_sales` from 101617.43 (true) to 101953.08 (if believed), `shipping` from 26700.89 (true) to 26796.58 (if believed)
- **test_flag** moves `orders` from 2984 (true) to 2987 (if believed), `gross_sales` from 117076.52 (true) to 117239.72 (if believed), `net_sales` from 101617.43 (true) to 101780.63 (if believed), `shipping` from 26700.89 (true) to 26717.82 (if believed)
  Orders in this store that carry it (first 12): #1505, #1676, #2131, #3534, #4255, #4787, #5335, #5856, #6304, #6688, #6810, #7605
- **kept_refund** moves `returns` from 1440.92 (true) to 1634.51 (if believed), `net_sales` from 101617.43 (true) to 101423.84 (if believed)
  Orders in this store that carry it (first 12): #3334, #3782, #5250, #6371, #7003, #7559, #8094, #8184, #8685, #9291, #9436, #10044
- **return_status** moves `returns` from 1440.92 (true) to 0.0 (if believed), `net_sales` from 101617.43 (true) to 103058.35 (if believed)
  Orders in this store that carry it (first 12): #1281, #1285, #1354, #1371, #1486, #1517, #1524, #1539, #1544, #1603, #1640, #1734
- **no_feed** moves `orders` from 2984 (true) to 2980 (if believed), `gross_sales` from 117076.52 (true) to 116913.77 (if believed), `discounts` from 14018.17 (true) to 14002.46 (if believed), `returns` from 1440.92 (true) to 1334.12 (if believed), `net_sales` from 101617.43 (true) to 101577.19 (if believed), `shipping` from 26700.89 (true) to 26679.97 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `orders` from 2984 (true) to 3075 (if believed), `gross_sales` from 117076.52 (true) to 122022.05 (if believed), `discounts` from 14018.17 (true) to 18945.7 (if believed), `net_sales` from 101617.43 (true) to 101635.43 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810
- **shipping_basis** moves `shipping` from 26700.89 (true) to 26709.84 (if believed)
  Orders in this store that carry it (first 5): #5327, #17147, #18771, #23044, #24200

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

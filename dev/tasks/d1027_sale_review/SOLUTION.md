# Solution note: d1027_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_nursery`: 133
- `units_sleepwear`: 164
- `units_swaddles`: 70
- `units_feeding`: 70
- `units_gift_sets`: 14
- `sales_nursery`: 13522.65
- `sales_sleepwear`: 5432.06
- `sales_swaddles`: 2326.51
- `sales_feeding`: 1607.3
- `sales_gift_sets`: 1134.0

## What moves the answer

- **set_pieces** moves `units_gift_sets` from 14 (true) to 56 (if believed)
  Orders in this store that carry it (first 12): #1192, #1233, #1250, #1283, #1284, #1325, #1343, #1371, #1375, #1424, #1438, #1462
- **store_time** moves `units_nursery` from 133 (true) to 129 (if believed), `units_sleepwear` from 164 (true) to 161 (if believed), `units_swaddles` from 70 (true) to 66 (if believed), `units_feeding` from 70 (true) to 62 (if believed), `units_gift_sets` from 14 (true) to 15 (if believed), `sales_nursery` from 13522.65 (true) to 13250.69 (if believed), `sales_sleepwear` from 5432.06 (true) to 5401.8 (if believed), `sales_swaddles` from 2326.51 (true) to 2194.75 (if believed), `sales_feeding` from 1607.3 (true) to 1461.18 (if believed), `sales_gift_sets` from 1134.0 (true) to 1215.0 (if believed)
- **no_feed** moves `units_nursery` from 133 (true) to 131 (if believed), `units_sleepwear` from 164 (true) to 161 (if believed), `units_swaddles` from 70 (true) to 69 (if believed), `units_gift_sets` from 14 (true) to 13 (if believed), `sales_nursery` from 13522.65 (true) to 13317.07 (if believed), `sales_sleepwear` from 5432.06 (true) to 5341.69 (if believed), `sales_swaddles` from 2326.51 (true) to 2297.72 (if believed), `sales_gift_sets` from 1134.0 (true) to 1053.0 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `units_nursery` from 133 (true) to 134 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

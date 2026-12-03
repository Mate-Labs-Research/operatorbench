# Solution note: d1011_sale_review

Family: sale_review (operations). Draw: natural.

## Answer

- `units_equipment`: 250
- `units_coffee`: 1004
- `units_merch`: 145
- `units_tasting_sets`: 89
- `units_no_product_type`: 6
- `sales_equipment`: 21793.62
- `sales_coffee`: 18637.13
- `sales_merch`: 3035.45
- `sales_tasting_sets`: 2669.2
- `sales_no_product_type`: 88.5

## What moves the answer

- **set_pieces** moves `units_tasting_sets` from 89 (true) to 267 (if believed)
  Orders in this store that carry it (first 12): #1373, #1376, #1391, #1395, #1397, #1404, #1408, #1409, #1419, #1431, #1434, #1456
- **store_time** moves `units_equipment` from 250 (true) to 246 (if believed), `units_coffee` from 1004 (true) to 974 (if believed), `units_merch` from 145 (true) to 143 (if believed), `units_tasting_sets` from 89 (true) to 81 (if believed), `sales_equipment` from 21793.62 (true) to 21773.82 (if believed), `sales_coffee` from 18637.13 (true) to 18283.24 (if believed), `sales_merch` from 3035.45 (true) to 2996.01 (if believed), `sales_tasting_sets` from 2669.2 (true) to 2439.28 (if believed)
- **cancel_refund** moves `units_equipment` from 250 (true) to 251 (if believed), `units_coffee` from 1004 (true) to 1007 (if believed), `units_merch` from 145 (true) to 147 (if believed), `sales_equipment` from 21793.62 (true) to 21904.62 (if believed), `sales_coffee` from 18637.13 (true) to 18692.25 (if believed), `sales_merch` from 3035.45 (true) to 3078.2 (if believed)
  Orders in this store that carry it (first 12): #1610, #1728, #2002, #2188, #2594, #3003, #3146, #3429, #3699, #4060, #4399, #5360
- **no_feed** moves `units_coffee` from 1004 (true) to 997 (if believed), `sales_coffee` from 18637.13 (true) to 18508.89 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `units_equipment` from 250 (true) to 301 (if believed), `units_coffee` from 1004 (true) to 1097 (if believed), `units_merch` from 145 (true) to 186 (if believed), `units_tasting_sets` from 89 (true) to 92 (if believed), `units_no_product_type` from 6 (true) to 12 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

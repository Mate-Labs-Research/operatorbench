# Solution note: d1019_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_backpacks`: 67
- `units_apparel`: 67
- `units_bags`: 46
- `units_accessories`: 72
- `units_travel_kits`: 16
- `units_no_product_type`: 8
- `sales_backpacks`: 9245.09
- `sales_apparel`: 4160.74
- `sales_bags`: 2907.9
- `sales_accessories`: 1776.64
- `sales_travel_kits`: 1360.0
- `sales_no_product_type`: 753.52

## What moves the answer

- **set_pieces** moves `units_travel_kits` from 16 (true) to 48 (if believed)
  Orders in this store that carry it (first 12): #1532, #1539, #1555, #1589, #1590, #1626, #1639, #1641, #1642, #1646, #1647, #1649
- **store_time** moves `units_backpacks` from 67 (true) to 64 (if believed), `units_apparel` from 67 (true) to 65 (if believed), `units_bags` from 46 (true) to 43 (if believed), `units_accessories` from 72 (true) to 70 (if believed), `units_travel_kits` from 16 (true) to 15 (if believed), `units_no_product_type` from 8 (true) to 7 (if believed), `sales_backpacks` from 9245.09 (true) to 8822.81 (if believed), `sales_apparel` from 4160.74 (true) to 4064.0 (if believed), `sales_bags` from 2907.9 (true) to 2722.76 (if believed), `sales_accessories` from 1776.64 (true) to 1724.56 (if believed), `sales_travel_kits` from 1360.0 (true) to 1275.0 (if believed), `sales_no_product_type` from 753.52 (true) to 651.13 (if believed)
- **paid_status** moves `units_backpacks` from 67 (true) to 71 (if believed), `units_apparel` from 67 (true) to 78 (if believed), `units_bags` from 46 (true) to 56 (if believed), `units_accessories` from 72 (true) to 78 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

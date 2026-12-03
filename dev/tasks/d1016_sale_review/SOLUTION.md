# Solution note: d1016_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 831
- `units_blankets`: 329
- `units_pillows`: 590
- `units_sheets`: 218
- `units_bath_sets`: 76
- `units_towels`: 236
- `sales_no_product_type`: 94477.13
- `sales_blankets`: 37001.7
- `sales_pillows`: 32906.79
- `sales_sheets`: 31465.53
- `sales_bath_sets`: 12160.0
- `sales_towels`: 10603.41

## What moves the answer

- **set_pieces** moves `units_bath_sets` from 76 (true) to 228 (if believed)
  Orders in this store that carry it (first 12): #1733, #1745, #1781, #1786, #1807, #1827, #1837, #1874, #1917, #1921, #1957, #1967
- **imported** moves `units_blankets` from 329 (true) to 331 (if believed), `units_bath_sets` from 76 (true) to 78 (if believed), `sales_blankets` from 37001.7 (true) to 37251.68 (if believed), `sales_bath_sets` from 12160.0 (true) to 12480.0 (if believed)
  Orders in this store that carry it (first 12): #2086, #2279, #3334, #4234, #5014, #5149, #5210, #5281, #5504, #6245, #6315, #6485
- **store_time** moves `units_no_product_type` from 831 (true) to 798 (if believed), `units_blankets` from 329 (true) to 308 (if believed), `units_sheets` from 218 (true) to 215 (if believed), `units_pillows` from 590 (true) to 553 (if believed), `units_towels` from 236 (true) to 221 (if believed), `sales_no_product_type` from 94477.13 (true) to 91776.15 (if believed), `sales_blankets` from 37001.7 (true) to 34982.23 (if believed), `sales_sheets` from 31465.53 (true) to 31494.94 (if believed), `sales_pillows` from 32906.79 (true) to 30976.63 (if believed), `sales_bath_sets` from 12160.0 (true) to 12080.0 (if believed), `sales_towels` from 10603.41 (true) to 10003.78 (if believed)
- **no_feed** moves `units_no_product_type` from 831 (true) to 828 (if believed), `units_blankets` from 329 (true) to 327 (if believed), `units_pillows` from 590 (true) to 588 (if believed), `units_sheets` from 218 (true) to 217 (if believed), `units_towels` from 236 (true) to 235 (if believed), `sales_no_product_type` from 94477.13 (true) to 94209.89 (if believed), `sales_blankets` from 37001.7 (true) to 36775.65 (if believed), `sales_pillows` from 32906.79 (true) to 32764.84 (if believed), `sales_sheets` from 31465.53 (true) to 31258.56 (if believed), `sales_towels` from 10603.41 (true) to 10557.51 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `units_no_product_type` from 831 (true) to 920 (if believed), `units_blankets` from 329 (true) to 355 (if believed), `units_pillows` from 590 (true) to 621 (if believed), `units_sheets` from 218 (true) to 266 (if believed), `units_towels` from 236 (true) to 270 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

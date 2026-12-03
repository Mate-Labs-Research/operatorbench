# Solution note: d1036_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 392
- `units_cookware`: 214
- `units_knives`: 253
- `units_sets`: 34
- `units_tools`: 333
- `sales_no_product_type`: 28639.41
- `sales_cookware`: 26710.31
- `sales_knives`: 18778.1
- `sales_sets`: 9040.9
- `sales_tools`: 8582.24

## What moves the answer

- **set_pieces** moves `units_sets` from 34 (true) to 136 (if believed)
  Orders in this store that carry it (first 12): CC3295, CC3309, CC3377, CC3398, CC3409, CC3420, CC3426, CC3454, CC3456, CC3472, CC3489, CC3494
- **store_time** moves `units_no_product_type` from 392 (true) to 372 (if believed), `units_cookware` from 214 (true) to 204 (if believed), `units_knives` from 253 (true) to 243 (if believed), `units_tools` from 333 (true) to 322 (if believed), `units_sets` from 34 (true) to 29 (if believed), `sales_no_product_type` from 28639.41 (true) to 26764.92 (if believed), `sales_cookware` from 26710.31 (true) to 25408.95 (if believed), `sales_knives` from 18778.1 (true) to 18593.12 (if believed), `sales_tools` from 8582.24 (true) to 8506.4 (if believed), `sales_sets` from 9040.9 (true) to 7757.62 (if believed)
- **test_flag** moves `units_cookware` from 214 (true) to 215 (if believed), `units_knives` from 253 (true) to 254 (if believed), `units_tools` from 333 (true) to 335 (if believed), `sales_cookware` from 26710.31 (true) to 26823.31 (if believed), `sales_knives` from 18778.1 (true) to 18900.1 (if believed), `sales_tools` from 8582.24 (true) to 8608.24 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4454, CC5401, CC5552, CC5631, CC5912, CC5993, CC6242, CC6616, CC6641, CC7663

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

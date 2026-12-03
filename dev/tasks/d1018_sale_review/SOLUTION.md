# Solution note: d1018_sale_review

Family: sale_review (operations). Draw: natural.

## Answer

- `units_cookware`: 346
- `units_knives`: 110
- `units_tools`: 312
- `units_sets`: 20
- `sales_cookware`: 50990.34
- `sales_knives`: 9814.36
- `sales_tools`: 8441.49
- `sales_sets`: 7680.0

## What moves the answer

- **set_pieces** moves `units_sets` from 20 (true) to 80 (if believed)
  Orders in this store that carry it (first 12): #4125, #4128, #4132, #4148, #4160, #4168, #4175, #4182, #4198, #4219, #4223, #4226
- **store_time** moves `units_cookware` from 346 (true) to 329 (if believed), `units_knives` from 110 (true) to 105 (if believed), `units_tools` from 312 (true) to 304 (if believed), `units_sets` from 20 (true) to 21 (if believed), `sales_cookware` from 50990.34 (true) to 48879.63 (if believed), `sales_knives` from 9814.36 (true) to 9197.04 (if believed), `sales_tools` from 8441.49 (true) to 8186.55 (if believed), `sales_sets` from 7680.0 (true) to 8006.4 (if believed)
- **no_feed** moves `units_cookware` from 346 (true) to 340 (if believed), `units_knives` from 110 (true) to 109 (if believed), `units_tools` from 312 (true) to 310 (if believed), `units_sets` from 20 (true) to 18 (if believed), `sales_cookware` from 50990.34 (true) to 50306.64 (if believed), `sales_knives` from 9814.36 (true) to 9681.76 (if believed), `sales_tools` from 8441.49 (true) to 8359.72 (if believed), `sales_sets` from 7680.0 (true) to 6912.0 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `units_cookware` from 346 (true) to 348 (if believed), `units_tools` from 312 (true) to 316 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

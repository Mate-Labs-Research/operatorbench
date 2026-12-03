# Solution note: d1026_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_outerwear`: 238
- `units_accessories`: 909
- `units_pants`: 242
- `units_no_product_type`: 116
- `units_tops`: 396
- `units_dresses`: 145
- `sales_outerwear`: 42609.12
- `sales_accessories`: 38715.07
- `sales_pants`: 25031.85
- `sales_no_product_type`: 19530.0
- `sales_tops`: 19410.98
- `sales_dresses`: 14710.53

## What moves the answer

- **addon** moves `units_dresses` from 145 (true) to 147 (if believed), `sales_dresses` from 14710.53 (true) to 14882.86 (if believed)
  Orders in this store that carry it (first 12): MS-7608, MS-8260, MS-8650, MS-9153, MS-9807, MS-10255, MS-11283, MS-11974, MS-12614, MS-13601, MS-14430, MS-14638
- **store_time** moves `units_outerwear` from 238 (true) to 229 (if believed), `units_accessories` from 909 (true) to 858 (if believed), `units_pants` from 242 (true) to 224 (if believed), `units_no_product_type` from 116 (true) to 111 (if believed), `units_tops` from 396 (true) to 366 (if believed), `units_dresses` from 145 (true) to 131 (if believed), `sales_outerwear` from 42609.12 (true) to 41232.52 (if believed), `sales_accessories` from 38715.07 (true) to 36563.65 (if believed), `sales_pants` from 25031.85 (true) to 23238.56 (if believed), `sales_no_product_type` from 19530.0 (true) to 18850.63 (if believed), `sales_tops` from 19410.98 (true) to 18267.61 (if believed), `sales_dresses` from 14710.53 (true) to 13201.26 (if believed)
- **paid_status** moves `units_outerwear` from 238 (true) to 239 (if believed), `units_pants` from 242 (true) to 246 (if believed), `units_tops` from 396 (true) to 398 (if believed), `units_dresses` from 145 (true) to 147 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1040_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 258
- `units_pens`: 110
- `units_planners`: 80
- `units_accessories`: 47
- `units_notebooks`: 37
- `sales_no_product_type`: 4448.75
- `sales_pens`: 1640.88
- `sales_planners`: 1364.18
- `sales_accessories`: 924.39
- `sales_notebooks`: 450.91

## What moves the answer

- **store_time** moves `units_no_product_type` from 258 (true) to 259 (if believed), `units_pens` from 110 (true) to 106 (if believed), `units_planners` from 80 (true) to 81 (if believed), `sales_no_product_type` from 4448.75 (true) to 4469.86 (if believed), `sales_pens` from 1640.88 (true) to 1555.7 (if believed), `sales_planners` from 1364.18 (true) to 1403.17 (if believed), `sales_accessories` from 924.39 (true) to 950.19 (if believed), `sales_notebooks` from 450.91 (true) to 453.27 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

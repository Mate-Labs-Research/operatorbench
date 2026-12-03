# Solution note: d1004_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_notebooks`: 483
- `units_planners`: 207
- `units_pens`: 226
- `units_accessories`: 197
- `units_no_product_type`: 68
- `sales_notebooks`: 8755.19
- `sales_planners`: 6542.17
- `sales_pens`: 4514.72
- `sales_accessories`: 4396.98
- `sales_no_product_type`: 1079.94

## What moves the answer

- **store_time** moves `units_notebooks` from 483 (true) to 460 (if believed), `units_planners` from 207 (true) to 209 (if believed), `units_pens` from 226 (true) to 224 (if believed), `units_accessories` from 197 (true) to 193 (if believed), `units_no_product_type` from 68 (true) to 70 (if believed), `sales_notebooks` from 8755.19 (true) to 8402.44 (if believed), `sales_planners` from 6542.17 (true) to 6648.99 (if believed), `sales_pens` from 4514.72 (true) to 4478.88 (if believed), `sales_accessories` from 4396.98 (true) to 4319.5 (if believed), `sales_no_product_type` from 1079.94 (true) to 1135.94 (if believed)
- **cancel_refund** moves `units_notebooks` from 483 (true) to 485 (if believed), `units_accessories` from 197 (true) to 198 (if believed), `sales_notebooks` from 8755.19 (true) to 8794.93 (if believed), `sales_accessories` from 4396.98 (true) to 4423.33 (if believed)
  Orders in this store that carry it (first 12): #4949, #4959, #4987, #5009, #5634, #6240, #6369, #6414, #6725, #7438, #7671, #7753
- **no_feed** moves `units_pens` from 226 (true) to 225 (if believed), `sales_pens` from 4514.72 (true) to 4489.22 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `units_notebooks` from 483 (true) to 486 (if believed), `units_planners` from 207 (true) to 212 (if believed), `units_pens` from 226 (true) to 234 (if believed), `units_accessories` from 197 (true) to 202 (if believed), `units_no_product_type` from 68 (true) to 72 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

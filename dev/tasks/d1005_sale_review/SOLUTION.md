# Solution note: d1005_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_powders`: 1239
- `units_capsules`: 411
- `units_no_product_type`: 207
- `units_starter_kits`: 70
- `units_accessories`: 274
- `sales_powders`: 55105.46
- `sales_capsules`: 13909.79
- `sales_no_product_type`: 7106.8
- `sales_starter_kits`: 5564.91
- `sales_accessories`: 5230.29

## What moves the answer

- **addon** moves `units_capsules` from 411 (true) to 412 (if believed), `sales_capsules` from 13909.79 (true) to 13954.79 (if believed)
  Orders in this store that carry it (first 12): #5384, #5904, #5987, #6022, #6412, #7101, #7609, #7852, #7909, #8389, #8955, #9470
- **set_pieces** moves `units_starter_kits` from 70 (true) to 210 (if believed)
  Orders in this store that carry it (first 12): #4478, #4521, #4526, #4537, #4542, #4574, #4585, #4588, #4626, #4630, #4639, #4648
- **store_time** moves `units_powders` from 1239 (true) to 1187 (if believed), `units_capsules` from 411 (true) to 383 (if believed), `units_no_product_type` from 207 (true) to 197 (if believed), `units_starter_kits` from 70 (true) to 66 (if believed), `units_accessories` from 274 (true) to 257 (if believed), `sales_powders` from 55105.46 (true) to 53462.7 (if believed), `sales_capsules` from 13909.79 (true) to 13193.73 (if believed), `sales_no_product_type` from 7106.8 (true) to 6678.55 (if believed), `sales_starter_kits` from 5564.91 (true) to 5342.87 (if believed), `sales_accessories` from 5230.29 (true) to 5001.25 (if believed)
- **cancel_refund** moves `units_powders` from 1239 (true) to 1244 (if believed), `units_starter_kits` from 70 (true) to 71 (if believed), `units_accessories` from 274 (true) to 276 (if believed), `sales_powders` from 55105.46 (true) to 55314.71 (if believed), `sales_starter_kits` from 5564.91 (true) to 5644.41 (if believed), `sales_accessories` from 5230.29 (true) to 5263.81 (if believed)
  Orders in this store that carry it (first 12): #4678, #5396, #6225, #6609, #6775, #7009, #7679, #8418, #8587, #8672, #8691, #8753
- **no_feed** moves `units_powders` from 1239 (true) to 1230 (if believed), `units_capsules` from 411 (true) to 408 (if believed), `units_accessories` from 274 (true) to 273 (if believed), `sales_powders` from 55105.46 (true) to 54675.11 (if believed), `sales_capsules` from 13909.79 (true) to 13837.79 (if believed), `sales_accessories` from 5230.29 (true) to 5210.17 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `units_powders` from 1239 (true) to 1247 (if believed), `units_capsules` from 411 (true) to 422 (if believed), `units_no_product_type` from 207 (true) to 213 (if believed), `units_accessories` from 274 (true) to 277 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

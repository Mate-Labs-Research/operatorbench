# Solution note: d1001_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_bags`: 374
- `units_backpacks`: 174
- `units_no_product_type`: 311
- `units_apparel`: 415
- `units_travel_kits`: 64
- `units_accessories`: 158
- `sales_bags`: 32161.74
- `sales_backpacks`: 22585.95
- `sales_no_product_type`: 22578.6
- `sales_apparel`: 21964.86
- `sales_travel_kits`: 6016.0
- `sales_accessories`: 4957.8

## What moves the answer

- **set_pieces** moves `units_travel_kits` from 64 (true) to 192 (if believed)
  Orders in this store that carry it (first 12): #4134, #4148, #4159, #4160, #4167, #4173, #4177, #4222, #4224, #4244, #4254, #4259
- **store_time** moves `units_bags` from 374 (true) to 347 (if believed), `units_no_product_type` from 311 (true) to 300 (if believed), `units_apparel` from 415 (true) to 400 (if believed), `units_accessories` from 158 (true) to 150 (if believed), `sales_bags` from 32161.74 (true) to 29739.73 (if believed), `sales_backpacks` from 22585.95 (true) to 22668.67 (if believed), `sales_no_product_type` from 22578.6 (true) to 22200.84 (if believed), `sales_apparel` from 21964.86 (true) to 21323.11 (if believed), `sales_travel_kits` from 6016.0 (true) to 5993.07 (if believed), `sales_accessories` from 4957.8 (true) to 4747.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1021_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 699
- `units_serums`: 338
- `units_moisturizers`: 248
- `units_kits`: 36
- `units_sun_care`: 110
- `units_cleansers`: 113
- `sales_no_product_type`: 28703.38
- `sales_serums`: 14902.58
- `sales_moisturizers`: 9474.16
- `sales_kits`: 4608.0
- `sales_sun_care`: 3011.9
- `sales_cleansers`: 2709.68

## What moves the answer

- **set_pieces** moves `units_kits` from 36 (true) to 108 (if believed)
  Orders in this store that carry it (first 12): #6124, #6141, #6144, #6149, #6205, #6240, #6257, #6263, #6293, #6294, #6301, #6306
- **store_time** moves `units_no_product_type` from 699 (true) to 692 (if believed), `units_serums` from 338 (true) to 341 (if believed), `units_moisturizers` from 248 (true) to 250 (if believed), `units_kits` from 36 (true) to 37 (if believed), `units_sun_care` from 110 (true) to 106 (if believed), `units_cleansers` from 113 (true) to 114 (if believed), `sales_no_product_type` from 28703.38 (true) to 28507.58 (if believed), `sales_serums` from 14902.58 (true) to 15134.97 (if believed), `sales_moisturizers` from 9474.16 (true) to 9648.12 (if believed), `sales_kits` from 4608.0 (true) to 4736.0 (if believed), `sales_sun_care` from 3011.9 (true) to 2955.39 (if believed), `sales_cleansers` from 2709.68 (true) to 2754.85 (if believed)
- **paid_status** moves `units_no_product_type` from 699 (true) to 753 (if believed), `units_serums` from 338 (true) to 360 (if believed), `units_moisturizers` from 248 (true) to 271 (if believed), `units_sun_care` from 110 (true) to 115 (if believed), `units_cleansers` from 113 (true) to 130 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

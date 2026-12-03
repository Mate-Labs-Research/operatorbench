# Solution note: d1039_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_serums`: 257
- `units_moisturizers`: 97
- `units_cleansers`: 123
- `units_sun_care`: 93
- `units_kits`: 19
- `sales_serums`: 13296.31
- `sales_moisturizers`: 4398.72
- `sales_cleansers`: 3212.04
- `sales_sun_care`: 2839.47
- `sales_kits`: 1653.0

## What moves the answer

- **set_pieces** moves `units_kits` from 19 (true) to 57 (if believed)
  Orders in this store that carry it (first 12): #7047, #7062, #7065, #7072, #7096, #7105, #7106, #7111, #7150, #7187, #7188, #7190
- **store_time** moves `units_serums` from 257 (true) to 243 (if believed), `units_moisturizers` from 97 (true) to 98 (if believed), `units_cleansers` from 123 (true) to 118 (if believed), `units_kits` from 19 (true) to 18 (if believed), `sales_serums` from 13296.31 (true) to 12504.39 (if believed), `sales_moisturizers` from 4398.72 (true) to 4414.76 (if believed), `sales_cleansers` from 3212.04 (true) to 3065.29 (if believed), `sales_sun_care` from 2839.47 (true) to 2827.64 (if believed), `sales_kits` from 1653.0 (true) to 1566.0 (if believed)
- **paid_status** moves `units_serums` from 257 (true) to 280 (if believed), `units_moisturizers` from 97 (true) to 112 (if believed), `units_cleansers` from 123 (true) to 138 (if believed), `units_sun_care` from 93 (true) to 101 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

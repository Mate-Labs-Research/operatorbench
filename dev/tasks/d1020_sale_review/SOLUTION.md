# Solution note: d1020_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 502
- `units_beds`: 139
- `units_food`: 106
- `units_toys`: 368
- `units_bundles`: 51
- `units_treats`: 111
- `sales_no_product_type`: 32287.11
- `sales_beds`: 13099.67
- `sales_food`: 6158.29
- `sales_toys`: 4806.8
- `sales_bundles`: 3519.0
- `sales_treats`: 1395.25

## What moves the answer

- **set_pieces** moves `units_bundles` from 51 (true) to 153 (if believed)
  Orders in this store that carry it (first 12): #4028, #4029, #4058, #4084, #4115, #4158, #4173, #4195, #4225, #4237, #4245, #4251
- **store_time** moves `units_no_product_type` from 502 (true) to 509 (if believed), `units_beds` from 139 (true) to 140 (if believed), `units_toys` from 368 (true) to 375 (if believed), `units_bundles` from 51 (true) to 47 (if believed), `sales_no_product_type` from 32287.11 (true) to 33324.54 (if believed), `sales_beds` from 13099.67 (true) to 13299.34 (if believed), `sales_food` from 6158.29 (true) to 6144.39 (if believed), `sales_toys` from 4806.8 (true) to 4908.03 (if believed), `sales_bundles` from 3519.0 (true) to 3243.0 (if believed), `sales_treats` from 1395.25 (true) to 1395.23 (if believed)
- **cancel_refund** moves `units_no_product_type` from 502 (true) to 503 (if believed), `units_beds` from 139 (true) to 140 (if believed), `units_toys` from 368 (true) to 369 (if believed), `sales_no_product_type` from 32287.11 (true) to 32301.56 (if believed), `sales_beds` from 13099.67 (true) to 13215.26 (if believed), `sales_toys` from 4806.8 (true) to 4821.25 (if believed)
  Orders in this store that carry it (first 12): #5987, #6685, #6996, #7181, #7352, #7608, #8894, #9316, #9491, #9968, #11798, #12678
- **paid_status** moves `units_no_product_type` from 502 (true) to 505 (if believed), `units_beds` from 139 (true) to 141 (if believed), `units_food` from 106 (true) to 108 (if believed), `units_toys` from 368 (true) to 371 (if believed), `units_treats` from 111 (true) to 112 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

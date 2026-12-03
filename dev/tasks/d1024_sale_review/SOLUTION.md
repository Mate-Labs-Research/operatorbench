# Solution note: d1024_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 319
- `units_teaware`: 141
- `units_tea`: 205
- `units_samplers`: 115
- `units_gift_sets`: 19
- `sales_no_product_type`: 12037.95
- `sales_teaware`: 4941.8
- `sales_tea`: 3689.89
- `sales_samplers`: 2985.88
- `sales_gift_sets`: 1481.25

## What moves the answer

- **set_pieces** moves `units_gift_sets` from 19 (true) to 76 (if believed)
  Orders in this store that carry it (first 12): #4197, #4208, #4223, #4241, #4297, #4320, #4324, #4342, #4345, #4371, #4393, #4408
- **store_time** moves `units_no_product_type` from 319 (true) to 313 (if believed), `units_teaware` from 141 (true) to 137 (if believed), `units_tea` from 205 (true) to 194 (if believed), `units_samplers` from 115 (true) to 108 (if believed), `units_gift_sets` from 19 (true) to 16 (if believed), `sales_no_product_type` from 12037.95 (true) to 11787.18 (if believed), `sales_teaware` from 4941.8 (true) to 4608.28 (if believed), `sales_tea` from 3689.89 (true) to 3530.62 (if believed), `sales_samplers` from 2985.88 (true) to 2840.42 (if believed), `sales_gift_sets` from 1481.25 (true) to 1244.25 (if believed)
- **no_feed** moves `units_tea` from 205 (true) to 204 (if believed), `sales_tea` from 3689.89 (true) to 3673.75 (if believed)
  Orders in this store that carry it (first 12): #4196, #4212, #4215, #4220, #4226, #4227, #4240, #4244, #4250, #4265, #4266, #4267
- **paid_status** moves `units_no_product_type` from 319 (true) to 320 (if believed), `units_tea` from 205 (true) to 206 (if believed), `units_samplers` from 115 (true) to 117 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

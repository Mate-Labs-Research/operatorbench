# Solution note: d1038_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_beds`: 95
- `units_food`: 144
- `units_no_product_type`: 135
- `units_bundles`: 30
- `units_toys`: 83
- `units_treats`: 102
- `sales_beds`: 9848.8
- `sales_food`: 6649.74
- `sales_no_product_type`: 5105.93
- `sales_bundles`: 2070.0
- `sales_toys`: 1337.44
- `sales_treats`: 1258.67

## What moves the answer

- **set_pieces** moves `units_bundles` from 30 (true) to 90 (if believed)
  Orders in this store that carry it (first 12): #9005-US, #9015-US, #9016-US, #9026-US, #9041-US, #9045-US, #9063-US, #9080-US, #9085-US, #9089-US, #9104-US, #9109-US
- **store_time** moves `units_beds` from 95 (true) to 96 (if believed), `units_food` from 144 (true) to 136 (if believed), `units_no_product_type` from 135 (true) to 128 (if believed), `units_toys` from 83 (true) to 80 (if believed), `units_treats` from 102 (true) to 98 (if believed), `sales_beds` from 9848.8 (true) to 10041.33 (if believed), `sales_food` from 6649.74 (true) to 6273.04 (if believed), `sales_no_product_type` from 5105.93 (true) to 4830.62 (if believed), `sales_toys` from 1337.44 (true) to 1268.93 (if believed), `sales_treats` from 1258.67 (true) to 1222.29 (if believed)
- **no_feed** moves `units_beds` from 95 (true) to 90 (if believed), `units_no_product_type` from 135 (true) to 133 (if believed), `units_toys` from 83 (true) to 82 (if believed), `units_treats` from 102 (true) to 99 (if believed), `sales_beds` from 9848.8 (true) to 9241.62 (if believed), `sales_no_product_type` from 5105.93 (true) to 4985.42 (if believed), `sales_toys` from 1337.44 (true) to 1313.36 (if believed), `sales_treats` from 1258.67 (true) to 1220.11 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `units_beds` from 95 (true) to 154 (if believed), `units_food` from 144 (true) to 216 (if believed), `units_no_product_type` from 135 (true) to 220 (if believed), `units_toys` from 83 (true) to 142 (if believed), `units_treats` from 102 (true) to 134 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

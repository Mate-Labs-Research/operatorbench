# Solution note: d1023_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 1058
- `units_capsules`: 624
- `units_powders`: 365
- `units_accessories`: 194
- `units_starter_kits`: 33
- `sales_no_product_type`: 30872.69
- `sales_capsules`: 19896.83
- `sales_powders`: 13716.71
- `sales_accessories`: 3207.04
- `sales_starter_kits`: 2738.08

## What moves the answer

- **addon** moves `units_capsules` from 624 (true) to 625 (if believed), `sales_capsules` from 19896.83 (true) to 19927.22 (if believed)
  Orders in this store that carry it (first 3): #8889, #11984, #18085
- **set_pieces** moves `units_starter_kits` from 33 (true) to 99 (if believed)
  Orders in this store that carry it (first 12): #5708, #5743, #5776, #5786, #5867, #5882, #5908, #5923, #5941, #5969, #5975, #5987
- **imported** moves `units_no_product_type` from 1058 (true) to 1059 (if believed), `units_capsules` from 624 (true) to 625 (if believed), `units_powders` from 365 (true) to 368 (if believed), `sales_no_product_type` from 30872.69 (true) to 30935.68 (if believed), `sales_capsules` from 19896.83 (true) to 19950.12 (if believed), `sales_powders` from 13716.71 (true) to 13914.39 (if believed)
  Orders in this store that carry it (first 12): #5695, #5696, #5697, #5698, #5699, #5700, #5701, #5702, #5703, #5704, #5705, #5706
- **store_time** moves `units_no_product_type` from 1058 (true) to 1012 (if believed), `units_capsules` from 624 (true) to 589 (if believed), `units_powders` from 365 (true) to 353 (if believed), `units_accessories` from 194 (true) to 178 (if believed), `sales_no_product_type` from 30872.69 (true) to 30322.36 (if believed), `sales_capsules` from 19896.83 (true) to 18946.5 (if believed), `sales_powders` from 13716.71 (true) to 13442.71 (if believed), `sales_accessories` from 3207.04 (true) to 3050.98 (if believed), `sales_starter_kits` from 2738.08 (true) to 2818.53 (if believed)
- **cancel_refund** moves `units_no_product_type` from 1058 (true) to 1059 (if believed), `units_capsules` from 624 (true) to 625 (if believed), `sales_no_product_type` from 30872.69 (true) to 30919.93 (if believed), `sales_capsules` from 19896.83 (true) to 19938.07 (if believed)
  Orders in this store that carry it (first 8): #9361, #10670, #12516, #12569, #14828, #18291, #19205, #19987
- **paid_status** moves `units_no_product_type` from 1058 (true) to 1062 (if believed), `units_accessories` from 194 (true) to 196 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1030_sale_review

Family: sale_review (operations). Draw: natural.

## Answer

- `units_equipment`: 533
- `units_recovery`: 515
- `units_apparel`: 610
- `units_mats`: 326
- `units_kits`: 30
- `sales_equipment`: 82128.39
- `sales_recovery`: 73257.52
- `sales_apparel`: 31480.9
- `sales_mats`: 21453.6
- `sales_kits`: 1710.0

## What moves the answer

- **set_pieces** moves `units_kits` from 30 (true) to 120 (if believed)
  Orders in this store that carry it (first 12): #4463, #4490, #4502, #4509, #4520, #4534, #4540, #4557, #4586, #4595, #4608, #4620
- **store_time** moves `units_equipment` from 533 (true) to 527 (if believed), `units_recovery` from 515 (true) to 517 (if believed), `units_apparel` from 610 (true) to 611 (if believed), `units_mats` from 326 (true) to 313 (if believed), `units_kits` from 30 (true) to 29 (if believed), `sales_equipment` from 82128.39 (true) to 83040.22 (if believed), `sales_recovery` from 73257.52 (true) to 72451.75 (if believed), `sales_apparel` from 31480.9 (true) to 31537.12 (if believed), `sales_mats` from 21453.6 (true) to 20655.42 (if believed), `sales_kits` from 1710.0 (true) to 1653.0 (if believed)
- **no_feed** moves `units_recovery` from 515 (true) to 511 (if believed), `sales_recovery` from 73257.52 (true) to 72775.19 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `units_equipment` from 533 (true) to 549 (if believed), `units_recovery` from 515 (true) to 532 (if believed), `units_apparel` from 610 (true) to 621 (if believed), `units_mats` from 326 (true) to 341 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

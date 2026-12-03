# Solution note: d1041_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_powders`: 626
- `units_capsules`: 475
- `units_accessories`: 275
- `units_starter_kits`: 12
- `sales_powders`: 34405.12
- `sales_capsules`: 16813.94
- `sales_accessories`: 6668.01
- `sales_starter_kits`: 1132.2

## What moves the answer

- **set_pieces** moves `units_starter_kits` from 12 (true) to 36 (if believed)
  Orders in this store that carry it (first 12): STU3962, STU3972, STU4097, STU4178, STU4213, STU4248, STU4249, STU4457, STU4803, STU4815, STU4819, STU4823
- **store_time** moves `units_powders` from 626 (true) to 622 (if believed), `units_capsules` from 475 (true) to 483 (if believed), `units_accessories` from 275 (true) to 268 (if believed), `sales_powders` from 34405.12 (true) to 34117.96 (if believed), `sales_capsules` from 16813.94 (true) to 17051.1 (if believed), `sales_accessories` from 6668.01 (true) to 6494.98 (if believed)
- **no_feed** moves `units_capsules` from 475 (true) to 473 (if believed), `units_accessories` from 275 (true) to 272 (if believed), `sales_capsules` from 16813.94 (true) to 16761.24 (if believed), `sales_accessories` from 6668.01 (true) to 6578.76 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `units_powders` from 626 (true) to 632 (if believed), `units_capsules` from 475 (true) to 477 (if believed), `units_accessories` from 275 (true) to 276 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

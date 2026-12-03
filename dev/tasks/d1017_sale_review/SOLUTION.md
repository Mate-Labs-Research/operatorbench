# Solution note: d1017_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_necklaces`: 603
- `units_rings`: 605
- `units_earrings`: 691
- `units_no_product_type`: 7
- `sales_necklaces`: 234113.03
- `sales_rings`: 151761.06
- `sales_earrings`: 131831.28
- `sales_no_product_type`: 909.95

## What moves the answer

- **store_time** moves `units_necklaces` from 603 (true) to 591 (if believed), `units_rings` from 605 (true) to 551 (if believed), `units_earrings` from 691 (true) to 696 (if believed), `sales_necklaces` from 234113.03 (true) to 227403.59 (if believed), `sales_rings` from 151761.06 (true) to 142432.5 (if believed), `sales_earrings` from 131831.28 (true) to 131036.01 (if believed)
- **no_feed** moves `units_necklaces` from 603 (true) to 592 (if believed), `units_rings` from 605 (true) to 600 (if believed), `units_earrings` from 691 (true) to 686 (if believed), `sales_necklaces` from 234113.03 (true) to 229794.19 (if believed), `sales_rings` from 151761.06 (true) to 150320.59 (if believed), `sales_earrings` from 131831.28 (true) to 130559.46 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `units_necklaces` from 603 (true) to 608 (if believed), `units_rings` from 605 (true) to 606 (if believed), `units_earrings` from 691 (true) to 692 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

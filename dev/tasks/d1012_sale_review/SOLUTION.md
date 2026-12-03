# Solution note: d1012_sale_review

Family: sale_review (operations). Draw: natural.

## Answer

- `units_no_product_type`: 595
- `units_equipment`: 239
- `units_mats`: 445
- `units_recovery`: 140
- `units_apparel`: 118
- `units_kits`: 23
- `sales_no_product_type`: 37504.93
- `sales_equipment`: 33327.93
- `sales_mats`: 28126.19
- `sales_recovery`: 12299.18
- `sales_apparel`: 4620.48
- `sales_kits`: 1411.64

## What moves the answer

- **addon** moves `units_no_product_type` from 595 (true) to 596 (if believed), `units_equipment` from 239 (true) to 240 (if believed), `units_mats` from 445 (true) to 446 (if believed), `sales_no_product_type` from 37504.93 (true) to 37611.12 (if believed), `sales_equipment` from 33327.93 (true) to 33368.72 (if believed), `sales_mats` from 28126.19 (true) to 28197.58 (if believed)
  Orders in this store that carry it (first 12): #4418, #5395, #5757, #5907, #8036, #8722, #11983, #12555, #12686, #13328, #13588, #14698
- **set_pieces** moves `units_kits` from 23 (true) to 92 (if believed)
  Orders in this store that carry it (first 12): #2637, #2653, #2674, #2685, #2701, #2724, #2735, #2740, #2741, #2769, #2816, #2823
- **store_time** moves `units_no_product_type` from 595 (true) to 593 (if believed), `units_equipment` from 239 (true) to 233 (if believed), `units_mats` from 445 (true) to 432 (if believed), `units_recovery` from 140 (true) to 141 (if believed), `units_apparel` from 118 (true) to 117 (if believed), `units_kits` from 23 (true) to 22 (if believed), `sales_no_product_type` from 37504.93 (true) to 37336.78 (if believed), `sales_equipment` from 33327.93 (true) to 32680.88 (if believed), `sales_mats` from 28126.19 (true) to 27378.85 (if believed), `sales_recovery` from 12299.18 (true) to 12619.12 (if believed), `sales_apparel` from 4620.48 (true) to 4543.58 (if believed), `sales_kits` from 1411.64 (true) to 1360.54 (if believed)
- **cancel_refund** moves `units_no_product_type` from 595 (true) to 596 (if believed), `sales_no_product_type` from 37504.93 (true) to 37579.72 (if believed)
  Orders in this store that carry it (first 12): #4289, #5638, #7382, #8056, #8668, #11862, #14273, #14307, #18138, #18878, #18893, #18905
- **no_feed** moves `units_no_product_type` from 595 (true) to 593 (if believed), `units_equipment` from 239 (true) to 238 (if believed), `units_mats` from 445 (true) to 444 (if believed), `sales_no_product_type` from 37504.93 (true) to 37209.14 (if believed), `sales_equipment` from 33327.93 (true) to 33123.93 (if believed), `sales_mats` from 28126.19 (true) to 28042.05 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `units_no_product_type` from 595 (true) to 611 (if believed), `units_equipment` from 239 (true) to 243 (if believed), `units_mats` from 445 (true) to 449 (if believed), `units_recovery` from 140 (true) to 145 (if believed), `units_apparel` from 118 (true) to 120 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1006_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_teaware`: 691
- `units_no_product_type`: 669
- `units_samplers`: 461
- `units_tea`: 500
- `units_gift_sets`: 53
- `sales_teaware`: 26364.33
- `sales_no_product_type`: 17460.2
- `sales_samplers`: 12573.46
- `sales_tea`: 9147.82
- `sales_gift_sets`: 2862.0

## What moves the answer

- **set_pieces** moves `units_gift_sets` from 53 (true) to 212 (if believed)
  Orders in this store that carry it (first 12): #6490, #6500, #6512, #6556, #6559, #6594, #6597, #6615, #6644, #6686, #6695, #6742
- **store_time** moves `units_teaware` from 691 (true) to 672 (if believed), `units_no_product_type` from 669 (true) to 645 (if believed), `units_samplers` from 461 (true) to 449 (if believed), `units_tea` from 500 (true) to 460 (if believed), `units_gift_sets` from 53 (true) to 52 (if believed), `sales_teaware` from 26364.33 (true) to 25549.92 (if believed), `sales_no_product_type` from 17460.2 (true) to 16693.97 (if believed), `sales_samplers` from 12573.46 (true) to 12068.72 (if believed), `sales_tea` from 9147.82 (true) to 8466.87 (if believed), `sales_gift_sets` from 2862.0 (true) to 2808.0 (if believed)
- **cancel_refund** moves `units_teaware` from 691 (true) to 692 (if believed), `units_no_product_type` from 669 (true) to 670 (if believed), `units_samplers` from 461 (true) to 462 (if believed), `sales_teaware` from 26364.33 (true) to 26443.38 (if believed), `sales_no_product_type` from 17460.2 (true) to 17487.4 (if believed), `sales_samplers` from 12573.46 (true) to 12593.86 (if believed)
  Orders in this store that carry it (first 12): #7853, #8106, #8544, #8941, #8958, #10071, #10732, #11113, #11236, #11279, #11423, #11457
- **no_feed** moves `units_teaware` from 691 (true) to 688 (if believed), `units_no_product_type` from 669 (true) to 666 (if believed), `units_samplers` from 461 (true) to 459 (if believed), `units_tea` from 500 (true) to 499 (if believed), `sales_teaware` from 26364.33 (true) to 26236.02 (if believed), `sales_no_product_type` from 17460.2 (true) to 17368.4 (if believed), `sales_samplers` from 12573.46 (true) to 12519.1 (if believed), `sales_tea` from 9147.82 (true) to 9120.62 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `units_teaware` from 691 (true) to 701 (if believed), `units_no_product_type` from 669 (true) to 685 (if believed), `units_samplers` from 461 (true) to 462 (if believed), `units_tea` from 500 (true) to 514 (if believed), `units_gift_sets` from 53 (true) to 57 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

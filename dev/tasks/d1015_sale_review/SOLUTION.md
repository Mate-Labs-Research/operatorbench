# Solution note: d1015_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_tools`: 511
- `units_shampoo`: 734
- `units_conditioner`: 424
- `units_styling`: 199
- `units_kits`: 34
- `sales_tools`: 30474.1
- `sales_shampoo`: 13872.01
- `sales_conditioner`: 8688.62
- `sales_styling`: 3307.88
- `sales_kits`: 1564.0

## What moves the answer

- **set_pieces** moves `units_kits` from 34 (true) to 102 (if believed)
  Orders in this store that carry it (first 12): #5739, #5790, #5806, #5815, #5823, #5845, #5883, #5939, #5940, #5972, #5983, #5984
- **store_time** moves `units_tools` from 511 (true) to 469 (if believed), `units_shampoo` from 734 (true) to 709 (if believed), `units_conditioner` from 424 (true) to 428 (if believed), `units_styling` from 199 (true) to 204 (if believed), `units_kits` from 34 (true) to 33 (if believed), `sales_tools` from 30474.1 (true) to 28696.73 (if believed), `sales_shampoo` from 13872.01 (true) to 13487.44 (if believed), `sales_conditioner` from 8688.62 (true) to 8675.41 (if believed), `sales_styling` from 3307.88 (true) to 3346.86 (if believed), `sales_kits` from 1564.0 (true) to 1518.0 (if believed)
- **cancel_refund** moves `units_tools` from 511 (true) to 512 (if believed), `sales_tools` from 30474.1 (true) to 30550.6 (if believed)
  Orders in this store that carry it (first 12): #5739, #6031, #6708, #7560, #7649, #7783, #8137, #8456, #9389, #9758, #9796, #10066
- **no_feed** moves `units_tools` from 511 (true) to 479 (if believed), `units_shampoo` from 734 (true) to 676 (if believed), `units_conditioner` from 424 (true) to 398 (if believed), `units_styling` from 199 (true) to 190 (if believed), `sales_tools` from 30474.1 (true) to 27728.83 (if believed), `sales_shampoo` from 13872.01 (true) to 12596.56 (if believed), `sales_conditioner` from 8688.62 (true) to 7982.66 (if believed), `sales_styling` from 3307.88 (true) to 3076.56 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `units_tools` from 511 (true) to 512 (if believed), `units_styling` from 199 (true) to 200 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

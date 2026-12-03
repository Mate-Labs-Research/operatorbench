# Solution note: d1009_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_no_product_type`: 225
- `units_nursery`: 76
- `units_swaddles`: 212
- `units_sleepwear`: 77
- `units_feeding`: 98
- `units_gift_sets`: 3
- `sales_no_product_type`: 16779.92
- `sales_nursery`: 7814.19
- `sales_swaddles`: 6979.2
- `sales_sleepwear`: 3172.36
- `sales_feeding`: 2672.64
- `sales_gift_sets`: 234.6

## What moves the answer

- **addon** moves `units_no_product_type` from 225 (true) to 226 (if believed), `units_sleepwear` from 77 (true) to 78 (if believed), `sales_no_product_type` from 16779.92 (true) to 16938.02 (if believed), `sales_sleepwear` from 3172.36 (true) to 3209.76 (if believed)
  Orders in this store that carry it (first 12): CG9295-D2C, CG9951-D2C, CG10661-D2C, CG10738-D2C, CG10922-D2C, CG11066-D2C, CG11819-D2C, CG13220-D2C, CG15183-D2C, CG16136-D2C, CG16153-D2C, CG16469-D2C
- **set_pieces** moves `units_gift_sets` from 3 (true) to 12 (if believed)
  Orders in this store that carry it (first 12): CG8299-D2C, CG8586-D2C, CG8597-D2C, CG9074-D2C, CG9315-D2C, CG9547-D2C, CG9617-D2C, CG9906-D2C, CG10228-D2C, CG10619-D2C, CG10780-D2C, CG10853-D2C
- **store_time** moves `units_no_product_type` from 225 (true) to 217 (if believed), `units_nursery` from 76 (true) to 74 (if believed), `units_swaddles` from 212 (true) to 208 (if believed), `units_sleepwear` from 77 (true) to 78 (if believed), `units_feeding` from 98 (true) to 100 (if believed), `sales_no_product_type` from 16779.92 (true) to 16285.63 (if believed), `sales_nursery` from 7814.19 (true) to 7635.69 (if believed), `sales_swaddles` from 6979.2 (true) to 6850.42 (if believed), `sales_sleepwear` from 3172.36 (true) to 3216.36 (if believed), `sales_feeding` from 2672.64 (true) to 2732.64 (if believed)
- **paid_status** moves `units_no_product_type` from 225 (true) to 226 (if believed), `units_nursery` from 76 (true) to 79 (if believed), `units_swaddles` from 212 (true) to 216 (if believed), `units_sleepwear` from 77 (true) to 82 (if believed), `units_feeding` from 98 (true) to 101 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

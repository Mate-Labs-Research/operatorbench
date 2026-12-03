# Solution note: d1033_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_tools`: 469
- `units_conditioner`: 784
- `units_shampoo`: 362
- `units_styling`: 244
- `units_kits`: 54
- `sales_tools`: 44026.57
- `sales_conditioner`: 19960.73
- `sales_shampoo`: 8699.51
- `sales_styling`: 5539.42
- `sales_kits`: 2803.88

## What moves the answer

- **set_pieces** moves `units_kits` from 54 (true) to 162 (if believed)
  Orders in this store that carry it (first 12): #SC4944, #SC4948, #SC4956, #SC4973, #SC4984, #SC4999, #SC5004, #SC5019, #SC5025, #SC5030, #SC5034, #SC5049
- **store_time** moves `units_tools` from 469 (true) to 430 (if believed), `units_conditioner` from 784 (true) to 731 (if believed), `units_shampoo` from 362 (true) to 354 (if believed), `units_styling` from 244 (true) to 224 (if believed), `units_kits` from 54 (true) to 50 (if believed), `sales_tools` from 44026.57 (true) to 40850.19 (if believed), `sales_conditioner` from 19960.73 (true) to 18687.32 (if believed), `sales_shampoo` from 8699.51 (true) to 8549.74 (if believed), `sales_styling` from 5539.42 (true) to 5208.58 (if believed), `sales_kits` from 2803.88 (true) to 2595.88 (if believed)
- **paid_status** moves `units_conditioner` from 784 (true) to 788 (if believed), `units_shampoo` from 362 (true) to 364 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1020_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2975
- `gross_sales`: 391458.4
- `discounts`: 41469.45
- `returns`: 3999.49
- `net_sales`: 345989.46
- `shipping`: 19147.21
- `gift_card_sales`: 1525.0

## What moves the answer

- **store_time** moves `orders` from 2975 (true) to 2968 (if believed), `gross_sales` from 391458.4 (true) to 390108.85 (if believed), `discounts` from 41469.45 (true) to 41059.22 (if believed), `net_sales` from 345989.46 (true) to 345050.14 (if believed), `shipping` from 19147.21 (true) to 19077.69 (if believed)
- **cancel_refund** moves `orders` from 2975 (true) to 2976 (if believed), `gross_sales` from 391458.4 (true) to 391741.2 (if believed), `discounts` from 41469.45 (true) to 41521.87 (if believed), `returns` from 3999.49 (true) to 4229.87 (if believed)
  Orders in this store that carry it (first 12): #5987, #6685, #6996, #7181, #7352, #7608, #8894, #9316, #9491, #9968, #11798, #12678
- **kept_refund** moves `returns` from 3999.49 (true) to 4131.95 (if believed), `net_sales` from 345989.46 (true) to 345857.0 (if believed)
  Orders in this store that carry it (first 12): #4574, #5740, #6061, #7485, #9691, #10657, #12947, #13145, #15183, #17146, #17442, #18373
- **return_status** moves `returns` from 3999.49 (true) to 4131.95 (if believed), `net_sales` from 345989.46 (true) to 345857.0 (if believed)
  Orders in this store that carry it (first 12): #4574, #5740, #6061, #7485, #9691, #10657, #12947, #13145, #15183, #17146, #17442, #18373
- **paid_status** moves `orders` from 2975 (true) to 3026 (if believed), `gross_sales` from 391458.4 (true) to 395658.61 (if believed), `discounts` from 41469.45 (true) to 45669.66 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699
- **shipping_basis** moves `shipping` from 19147.21 (true) to 19230.93 (if believed)
  Orders in this store that carry it (first 12): #4206, #4225, #4283, #4562, #4564, #4890, #5312, #5427, #5467, #5792, #6390, #7183

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

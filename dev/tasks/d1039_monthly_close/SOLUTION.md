# Solution note: d1039_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 1575
- `gross_sales`: 106032.14
- `discounts`: 10932.0
- `returns`: 3628.78
- `net_sales`: 91471.36
- `shipping`: 7052.48
- `gift_card_sales`: 175.0

## What moves the answer

- **store_time** moves `orders` from 1575 (true) to 1570 (if believed), `gross_sales` from 106032.14 (true) to 105362.71 (if believed), `discounts` from 10932.0 (true) to 10762.2 (if believed), `returns` from 3628.78 (true) to 3516.36 (if believed), `net_sales` from 91471.36 (true) to 91084.15 (if believed), `shipping` from 7052.48 (true) to 6993.3 (if believed), `gift_card_sales` from 175.0 (true) to 200.0 (if believed)
- **kept_refund** moves `returns` from 3628.78 (true) to 3729.5 (if believed), `net_sales` from 91471.36 (true) to 91370.64 (if believed)
  Orders in this store that carry it (first 12): #7767, #7933, #7947, #8584, #8825, #9477, #10009, #10306, #10308, #11012, #12210, #12894
- **return_status** moves `returns` from 3628.78 (true) to 0.0 (if believed), `net_sales` from 91471.36 (true) to 95100.14 (if believed)
  Orders in this store that carry it (first 12): #7130, #7134, #7152, #7165, #7169, #7186, #7205, #7208, #7231, #7266, #7280, #7282
- **no_feed** moves `orders` from 1575 (true) to 1574 (if believed), `gross_sales` from 106032.14 (true) to 105961.08 (if believed), `net_sales` from 91471.36 (true) to 91400.3 (if believed)
  Orders in this store that carry it (first 12): #7056, #7073, #7093, #7273, #7402, #7445, #7451, #7458, #7508, #7577, #7591, #7643
- **paid_status** moves `orders` from 1575 (true) to 1681 (if believed), `gross_sales` from 106032.14 (true) to 116095.87 (if believed), `discounts` from 10932.0 (true) to 20995.73 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204
- **shipping_basis** moves `shipping` from 7052.48 (true) to 7132.51 (if believed)
  Orders in this store that carry it (first 12): #7273, #7822, #9493, #10291, #10654, #10884, #11006, #18316, #18901, #24578, #27964, #28494

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

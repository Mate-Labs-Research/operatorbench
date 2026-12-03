# Solution note: d1026_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3200
- `gross_sales`: 677687.66
- `discounts`: 41757.78
- `returns`: 1234.89
- `net_sales`: 634694.99
- `shipping`: 13242.09
- `gift_card_sales`: 1400.0

## What moves the answer

- **failed_refund** moves `returns` from 1234.89 (true) to 2425.93 (if believed), `net_sales` from 634694.99 (true) to 633503.95 (if believed)
  Orders in this store that carry it (first 10): MS-7806, MS-9176, MS-12831, MS-12943, MS-13583, MS-18506, MS-20169, MS-20641, MS-21049, MS-21639
- **addon** moves `gross_sales` from 677687.66 (true) to 678082.79 (if believed), `discounts` from 41757.78 (true) to 41813.8 (if believed), `net_sales` from 634694.99 (true) to 635034.1 (if believed)
  Orders in this store that carry it (first 12): MS-7608, MS-8260, MS-8650, MS-9153, MS-9807, MS-10255, MS-11283, MS-11974, MS-12614, MS-13601, MS-14430, MS-14638
- **store_time** moves `orders` from 3200 (true) to 3183 (if believed), `gross_sales` from 677687.66 (true) to 676127.31 (if believed), `discounts` from 41757.78 (true) to 41513.29 (if believed), `net_sales` from 634694.99 (true) to 633379.13 (if believed), `shipping` from 13242.09 (true) to 13178.89 (if believed), `gift_card_sales` from 1400.0 (true) to 1250.0 (if believed)
- **kept_refund** moves `returns` from 1234.89 (true) to 1358.18 (if believed), `net_sales` from 634694.99 (true) to 634571.7 (if believed)
  Orders in this store that carry it (first 6): MS-7408, MS-11873, MS-19616, MS-20052, MS-20169, MS-21639
- **return_status** moves `returns` from 1234.89 (true) to 505.13 (if believed), `net_sales` from 634694.99 (true) to 635424.75 (if believed)
  Orders in this store that carry it (first 12): MS-7408, MS-8439, MS-8852, MS-9077, MS-9973, MS-10377, MS-11873, MS-12556, MS-13512, MS-15007, MS-16654, MS-17098
- **no_feed** moves `orders` from 3200 (true) to 3199 (if believed), `gross_sales` from 677687.66 (true) to 677547.71 (if believed), `discounts` from 41757.78 (true) to 41728.78 (if believed), `returns` from 1234.89 (true) to 1123.94 (if believed)
  Orders in this store that carry it (first 12): MS-5937, MS-5938, MS-5939, MS-6043, MS-7242, MS-7253, MS-7259, MS-7266, MS-7268, MS-7269, MS-7289, MS-7296
- **paid_status** moves `orders` from 3200 (true) to 3219 (if believed), `gross_sales` from 677687.66 (true) to 682527.4 (if believed), `discounts` from 41757.78 (true) to 46597.52 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

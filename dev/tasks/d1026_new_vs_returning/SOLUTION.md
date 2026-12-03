# Solution note: d1026_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1486
- `returning_customers`: 945
- `new_customer_orders`: 1543
- `new_customer_product_sales`: 303424.34
- `returning_customer_product_sales`: 173698.17

## What moves the answer

- **typed_payment** moves `new_customer_orders` from 1543 (true) to 1544 (if believed), `new_customer_product_sales` from 303424.34 (true) to 303618.34 (if believed)
  Orders in this store that carry it (first 5): MS-8026, MS-12778, MS-15043, MS-17296, MS-18991
- **addon** moves `new_customer_product_sales` from 303424.34 (true) to 303508.22 (if believed)
  Orders in this store that carry it (first 12): MS-7608, MS-8260, MS-8650, MS-9153, MS-9807, MS-10255, MS-11283, MS-11974, MS-12614, MS-13601, MS-14430, MS-14638
- **store_time** moves `new_customers` from 1486 (true) to 1488 (if believed), `returning_customers` from 945 (true) to 943 (if believed), `new_customer_orders` from 1543 (true) to 1545 (if believed), `new_customer_product_sales` from 303424.34 (true) to 304212.39 (if believed), `returning_customer_product_sales` from 173698.17 (true) to 173580.83 (if believed)
- **return_status** moves `new_customer_product_sales` from 303424.34 (true) to 303824.46 (if believed), `returning_customer_product_sales` from 173698.17 (true) to 173833.31 (if believed)
  Orders in this store that carry it (first 12): MS-7408, MS-8439, MS-8852, MS-9077, MS-9973, MS-10377, MS-11873, MS-12556, MS-13512, MS-15007, MS-16654, MS-17098
- **paid_status** moves `new_customers` from 1486 (true) to 1491 (if believed), `returning_customers` from 945 (true) to 956 (if believed), `new_customer_orders` from 1543 (true) to 1551 (if believed), `new_customer_product_sales` from 303424.34 (true) to 303057.62 (if believed), `returning_customer_product_sales` from 173698.17 (true) to 174258.89 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894
- **order_count** moves `new_customers` from 1486 (true) to 1071 (if believed), `returning_customers` from 945 (true) to 1360 (if believed), `new_customer_orders` from 1543 (true) to 1115 (if believed), `new_customer_product_sales` from 303424.34 (true) to 217624.51 (if believed), `returning_customer_product_sales` from 173698.17 (true) to 259498.0 (if believed)
  Orders in this store that carry it (first 12): MS-5936, MS-5938, MS-5942, MS-5944, MS-5947, MS-5948, MS-5949, MS-5951, MS-5952, MS-5955, MS-5957, MS-5958

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

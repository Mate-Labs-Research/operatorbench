# Solution note: d1022_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1999
- `returning_customers`: 625
- `new_customer_orders`: 2089
- `new_customer_product_sales`: 69590.11
- `returning_customer_product_sales`: 23155.2

## What moves the answer

- **typed_payment** moves `returning_customers` from 625 (true) to 626 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 23179.2 (if believed)
  Orders in this store that carry it (first 11): #5856, #6810, #7640, #7885, #10523, #11192, #11930, #15584, #16315, #16413, #21921
- **store_time** moves `new_customers` from 1999 (true) to 2003 (if believed), `returning_customers` from 625 (true) to 626 (if believed), `new_customer_orders` from 2089 (true) to 2095 (if believed), `new_customer_product_sales` from 69590.11 (true) to 69611.72 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 23085.07 (if believed)
- **test_flag** moves `returning_customers` from 625 (true) to 626 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 23185.2 (if believed)
  Orders in this store that carry it (first 12): #1505, #1676, #2131, #3534, #4255, #4787, #5335, #5856, #6304, #6688, #6810, #7605
- **return_status** moves `new_customer_product_sales` from 69590.11 (true) to 70428.8 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 23617.84 (if believed)
  Orders in this store that carry it (first 12): #1281, #1285, #1354, #1371, #1486, #1517, #1524, #1539, #1544, #1603, #1640, #1734
- **no_feed** moves `new_customers` from 1999 (true) to 1997 (if believed), `new_customer_orders` from 2089 (true) to 2087 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `new_customers` from 1999 (true) to 2049 (if believed), `returning_customers` from 625 (true) to 656 (if believed), `new_customer_orders` from 2089 (true) to 2143 (if believed), `new_customer_product_sales` from 69590.11 (true) to 69470.26 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 23299.05 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810
- **order_count** moves `new_customers` from 1999 (true) to 2063 (if believed), `returning_customers` from 625 (true) to 561 (if believed), `new_customer_orders` from 2089 (true) to 2157 (if believed), `new_customer_product_sales` from 69590.11 (true) to 72006.34 (if believed), `returning_customer_product_sales` from 23155.2 (true) to 20738.97 (if believed)
  Orders in this store that carry it (first 12): #1240, #1257, #1273, #1280, #1286, #1306, #1312, #1317, #1320, #1327, #1343, #1346

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

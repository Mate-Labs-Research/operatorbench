# Solution note: d1011_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1740
- `returning_customers`: 486
- `new_customer_orders`: 1834
- `new_customer_product_sales`: 87058.83
- `returning_customer_product_sales`: 23260.63

## What moves the answer

- **store_time** moves `new_customers` from 1740 (true) to 1731 (if believed), `returning_customers` from 486 (true) to 485 (if believed), `new_customer_orders` from 1834 (true) to 1825 (if believed), `new_customer_product_sales` from 87058.83 (true) to 85670.43 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 23333.95 (if believed)
- **cancel_refund** moves `new_customers` from 1740 (true) to 1743 (if believed), `returning_customers` from 486 (true) to 487 (if believed), `new_customer_orders` from 1834 (true) to 1839 (if believed)
  Orders in this store that carry it (first 12): #1610, #1728, #2002, #2188, #2594, #3003, #3146, #3429, #3699, #4060, #4399, #5360
- **kept_refund** moves `new_customer_product_sales` from 87058.83 (true) to 86284.88 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 23137.6 (if believed)
  Orders in this store that carry it (first 12): #1420, #1475, #1583, #1628, #1638, #1652, #1670, #1697, #1739, #1831, #1979, #1988
- **return_status** moves `new_customer_product_sales` from 87058.83 (true) to 107407.65 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 28855.91 (if believed)
  Orders in this store that carry it (first 12): #1371, #1374, #1375, #1381, #1382, #1384, #1389, #1399, #1403, #1405, #1423, #1424
- **no_feed** moves `new_customers` from 1740 (true) to 1727 (if believed), `returning_customers` from 486 (true) to 475 (if believed), `new_customer_orders` from 1834 (true) to 1820 (if believed), `new_customer_product_sales` from 87058.83 (true) to 87213.97 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 23030.84 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `new_customers` from 1740 (true) to 1896 (if believed), `returning_customers` from 486 (true) to 569 (if believed), `new_customer_orders` from 1834 (true) to 2018 (if believed), `new_customer_product_sales` from 87058.83 (true) to 84810.94 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 25508.52 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603
- **order_count** moves `new_customers` from 1740 (true) to 1703 (if believed), `returning_customers` from 486 (true) to 523 (if believed), `new_customer_orders` from 1834 (true) to 1795 (if believed), `new_customer_product_sales` from 87058.83 (true) to 84684.56 (if believed), `returning_customer_product_sales` from 23260.63 (true) to 25634.9 (if believed)
  Orders in this store that carry it (first 12): #1385, #1443, #1473, #1474, #1480, #1567, #1595, #1651, #1655, #1666, #1674, #1686

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

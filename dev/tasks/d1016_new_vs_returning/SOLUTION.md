# Solution note: d1016_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1280
- `returning_customers`: 404
- `new_customer_orders`: 1388
- `new_customer_product_sales`: 438427.79
- `returning_customer_product_sales`: 130949.38

## What moves the answer

- **store_time** moves `new_customers` from 1280 (true) to 1276 (if believed), `returning_customers` from 404 (true) to 402 (if believed), `new_customer_orders` from 1388 (true) to 1381 (if believed), `new_customer_product_sales` from 438427.79 (true) to 432222.75 (if believed), `returning_customer_product_sales` from 130949.38 (true) to 130929.64 (if believed)
- **cancel_refund** moves `new_customers` from 1280 (true) to 1282 (if believed), `new_customer_orders` from 1388 (true) to 1390 (if believed)
  Orders in this store that carry it (first 12): #1958, #2647, #4367, #5397, #6367, #7529, #8035, #9193, #9405, #9952, #11361, #11566
- **return_status** moves `new_customer_product_sales` from 438427.79 (true) to 438549.29 (if believed)
  Orders in this store that carry it (first 1): #6799
- **no_feed** moves `new_customers` from 1280 (true) to 1270 (if believed), `returning_customers` from 404 (true) to 401 (if believed), `new_customer_orders` from 1388 (true) to 1377 (if believed), `new_customer_product_sales` from 438427.79 (true) to 439195.76 (if believed), `returning_customer_product_sales` from 130949.38 (true) to 130181.41 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `new_customers` from 1280 (true) to 1421 (if believed), `returning_customers` from 404 (true) to 479 (if believed), `new_customer_orders` from 1388 (true) to 1560 (if believed), `new_customer_product_sales` from 438427.79 (true) to 429383.48 (if believed), `returning_customer_product_sales` from 130949.38 (true) to 139993.69 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888
- **order_count** moves `new_customers` from 1280 (true) to 1248 (if believed), `returning_customers` from 404 (true) to 436 (if believed), `new_customer_orders` from 1388 (true) to 1354 (if believed), `new_customer_product_sales` from 438427.79 (true) to 428789.04 (if believed), `returning_customer_product_sales` from 130949.38 (true) to 140588.13 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

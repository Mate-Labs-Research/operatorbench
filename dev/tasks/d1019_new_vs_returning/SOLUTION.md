# Solution note: d1019_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 205
- `returning_customers`: 52
- `new_customer_orders`: 211
- `new_customer_product_sales`: 42197.77
- `returning_customer_product_sales`: 10017.15

## What moves the answer

- **store_time** moves `new_customers` from 205 (true) to 203 (if believed), `returning_customers` from 52 (true) to 51 (if believed), `new_customer_orders` from 211 (true) to 208 (if believed), `new_customer_product_sales` from 42197.77 (true) to 41464.95 (if believed), `returning_customer_product_sales` from 10017.15 (true) to 10055.62 (if believed)
- **cancel_refund** moves `returning_customers` from 52 (true) to 55 (if believed), `new_customer_product_sales` from 42197.77 (true) to 42171.53 (if believed), `returning_customer_product_sales` from 10017.15 (true) to 10043.39 (if believed)
  Orders in this store that carry it (first 12): #1626, #1835, #1973, #2224, #2317, #2469, #2667, #2698, #2707, #2924, #3114, #3150
- **return_status** moves `new_customer_product_sales` from 42197.77 (true) to 42486.58 (if believed), `returning_customer_product_sales` from 10017.15 (true) to 10114.32 (if believed)
  Orders in this store that carry it (first 12): #1694, #1773, #1779, #1802, #1915, #2114, #2202, #2220, #2274, #2276, #2376, #2645
- **paid_status** moves `new_customers` from 205 (true) to 233 (if believed), `returning_customers` from 52 (true) to 81 (if believed), `new_customer_orders` from 211 (true) to 241 (if believed), `new_customer_product_sales` from 42197.77 (true) to 41194.75 (if believed), `returning_customer_product_sales` from 10017.15 (true) to 11020.17 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700
- **order_count** moves `new_customers` from 205 (true) to 196 (if believed), `returning_customers` from 52 (true) to 61 (if believed), `new_customer_orders` from 211 (true) to 202 (if believed), `new_customer_product_sales` from 42197.77 (true) to 41387.98 (if believed), `returning_customer_product_sales` from 10017.15 (true) to 10826.94 (if believed)
  Orders in this store that carry it (first 12): #1545, #1559, #1563, #1576, #1625, #1629, #1649, #1703, #1743, #1791, #1892, #1927

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1027_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 282
- `returning_customers`: 87
- `new_customer_orders`: 304
- `new_customer_product_sales`: 29400.31
- `returning_customer_product_sales`: 9521.02

## What moves the answer

- **store_time** moves `new_customer_product_sales` from 29400.31 (true) to 29583.47 (if believed), `returning_customer_product_sales` from 9521.02 (true) to 9029.07 (if believed)
- **cancel_refund** moves `new_customers` from 282 (true) to 283 (if believed), `new_customer_orders` from 304 (true) to 305 (if believed)
  Orders in this store that carry it (first 1): #2961
- **kept_refund** moves `new_customer_product_sales` from 29400.31 (true) to 29337.68 (if believed)
  Orders in this store that carry it (first 7): #1772, #2339, #2685, #3419, #3458, #5844, #6628
- **return_status** moves `new_customer_product_sales` from 29400.31 (true) to 32255.61 (if believed), `returning_customer_product_sales` from 9521.02 (true) to 9973.17 (if believed)
  Orders in this store that carry it (first 12): #1172, #1218, #1237, #1240, #1345, #1348, #1365, #1388, #1395, #1439, #1442, #1446
- **no_feed** moves `new_customers` from 282 (true) to 280 (if believed), `returning_customers` from 87 (true) to 82 (if believed), `new_customer_orders` from 304 (true) to 302 (if believed), `new_customer_product_sales` from 29400.31 (true) to 29408.59 (if believed), `returning_customer_product_sales` from 9521.02 (true) to 9494.68 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `new_customers` from 282 (true) to 285 (if believed), `returning_customers` from 87 (true) to 91 (if believed), `new_customer_orders` from 304 (true) to 311 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

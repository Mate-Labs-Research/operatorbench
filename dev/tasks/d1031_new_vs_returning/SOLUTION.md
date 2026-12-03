# Solution note: d1031_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2012
- `returning_customers`: 671
- `new_customer_orders`: 2068
- `new_customer_product_sales`: 546402.62
- `returning_customer_product_sales`: 173222.56

## What moves the answer

- **store_time** moves `new_customers` from 2012 (true) to 2018 (if believed), `returning_customers` from 671 (true) to 672 (if believed), `new_customer_orders` from 2068 (true) to 2077 (if believed), `new_customer_product_sales` from 546402.62 (true) to 548679.92 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 171614.07 (if believed)
- **cancel_refund** moves `new_customers` from 2012 (true) to 2014 (if believed), `returning_customers` from 671 (true) to 673 (if believed), `new_customer_orders` from 2068 (true) to 2070 (if believed), `new_customer_product_sales` from 546402.62 (true) to 545950.37 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 173674.81 (if believed)
  Orders in this store that carry it (first 12): #8993, #10011, #10546, #11502, #12888, #13112, #13677, #14908, #15572, #16193, #16738, #19243
- **kept_refund** moves `new_customer_product_sales` from 546402.62 (true) to 540868.92 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 171400.67 (if believed)
  Orders in this store that carry it (first 12): #8602, #8648, #8702, #8716, #8795, #9022, #9064, #9127, #9130, #9183, #9185, #9313
- **return_status** moves `new_customer_product_sales` from 546402.62 (true) to 632605.6 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 211410.12 (if believed)
  Orders in this store that carry it (first 12): #8590, #8591, #8597, #8600, #8604, #8609, #8625, #8629, #8631, #8633, #8642, #8644
- **no_feed** moves `new_customers` from 2012 (true) to 1986 (if believed), `returning_customers` from 671 (true) to 632 (if believed), `new_customer_orders` from 2068 (true) to 2039 (if believed), `new_customer_product_sales` from 546402.62 (true) to 549121.02 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 170104.51 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `new_customers` from 2012 (true) to 2068 (if believed), `returning_customers` from 671 (true) to 713 (if believed), `new_customer_orders` from 2068 (true) to 2130 (if believed), `new_customer_product_sales` from 546402.62 (true) to 543907.91 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 175717.27 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955
- **order_count** moves `new_customers` from 2012 (true) to 1995 (if believed), `returning_customers` from 671 (true) to 688 (if believed), `new_customer_orders` from 2068 (true) to 2051 (if believed), `new_customer_product_sales` from 546402.62 (true) to 544063.26 (if believed), `returning_customer_product_sales` from 173222.56 (true) to 175561.92 (if believed)
  Orders in this store that carry it (first 12): #8590, #8595, #8614, #8747, #8751, #8814, #8841, #8860, #8971, #9126, #9136, #9140

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

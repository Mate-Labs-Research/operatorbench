# Solution note: d1032_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 2316
- `returning_customers`: 803
- `new_customer_orders`: 2388
- `new_customer_product_sales`: 224486.3
- `returning_customer_product_sales`: 87370.17

## What moves the answer

- **imported** moves `new_customers` from 2316 (true) to 2315 (if believed), `new_customer_orders` from 2388 (true) to 2387 (if believed), `new_customer_product_sales` from 224486.3 (true) to 224315.51 (if believed)
  Orders in this store that carry it (first 12): #2313, #2365, #3073, #3614, #3736, #3809, #3868, #4036, #4159, #4169, #4354, #4603
- **store_time** moves `new_customers` from 2316 (true) to 2317 (if believed), `returning_customers` from 803 (true) to 809 (if believed), `new_customer_orders` from 2388 (true) to 2389 (if believed), `new_customer_product_sales` from 224486.3 (true) to 224714.82 (if believed), `returning_customer_product_sales` from 87370.17 (true) to 87497.06 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 224486.3 (true) to 224358.05 (if believed)
  Orders in this store that carry it (first 12): #3422, #4033, #4194, #5635, #6471, #7109, #7371, #8599, #11285, #12502, #18121, #19095
- **return_status** moves `new_customer_product_sales` from 224486.3 (true) to 225303.22 (if believed), `returning_customer_product_sales` from 87370.17 (true) to 87645.0 (if believed)
  Orders in this store that carry it (first 12): #2298, #2464, #2704, #2908, #3008, #3422, #3488, #3573, #3662, #3701, #3704, #4033
- **no_feed** moves `returning_customers` from 803 (true) to 795 (if believed), `new_customer_product_sales` from 224486.3 (true) to 224749.75 (if believed), `returning_customer_product_sales` from 87370.17 (true) to 87106.72 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245
- **paid_status** moves `new_customers` from 2316 (true) to 2315 (if believed), `returning_customers` from 803 (true) to 805 (if believed), `new_customer_orders` from 2388 (true) to 2387 (if believed), `new_customer_product_sales` from 224486.3 (true) to 224315.55 (if believed), `returning_customer_product_sales` from 87370.17 (true) to 87540.92 (if believed)
  Orders in this store that carry it (first 2): #9301, #19801
- **order_count** moves `new_customers` from 2316 (true) to 1071 (if believed), `returning_customers` from 803 (true) to 2048 (if believed), `new_customer_orders` from 2388 (true) to 1107 (if believed), `new_customer_product_sales` from 224486.3 (true) to 101171.14 (if believed), `returning_customer_product_sales` from 87370.17 (true) to 210685.33 (if believed)
  Orders in this store that carry it (first 12): #2156, #2157, #2158, #2159, #2160, #2161, #2162, #2164, #2166, #2168, #2170, #2171

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

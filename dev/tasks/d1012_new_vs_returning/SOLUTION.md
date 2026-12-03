# Solution note: d1012_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2232
- `returning_customers`: 598
- `new_customer_orders`: 2349
- `new_customer_product_sales`: 508599.24
- `returning_customer_product_sales`: 95365.3

## What moves the answer

- **addon** moves `new_customer_product_sales` from 508599.24 (true) to 509307.99 (if believed)
  Orders in this store that carry it (first 12): #4418, #5395, #5757, #5907, #8036, #8722, #11983, #12555, #12686, #13328, #13588, #14698
- **store_time** moves `new_customers` from 2232 (true) to 2208 (if believed), `returning_customers` from 598 (true) to 601 (if believed), `new_customer_orders` from 2349 (true) to 2326 (if believed), `new_customer_product_sales` from 508599.24 (true) to 502854.55 (if believed), `returning_customer_product_sales` from 95365.3 (true) to 96678.17 (if believed)
- **cancel_refund** moves `new_customers` from 2232 (true) to 2235 (if believed), `new_customer_orders` from 2349 (true) to 2352 (if believed)
  Orders in this store that carry it (first 12): #4289, #5638, #7382, #8056, #8668, #11862, #14273, #14307, #18138, #18878, #18893, #18905
- **return_status** moves `new_customer_product_sales` from 508599.24 (true) to 509016.66 (if believed), `returning_customer_product_sales` from 95365.3 (true) to 95439.54 (if believed)
  Orders in this store that carry it (first 12): #2742, #3129, #3147, #3727, #3894, #5630, #5768, #5782, #6130, #7036, #7442, #7670
- **no_feed** moves `new_customers` from 2232 (true) to 2225 (if believed), `returning_customers` from 598 (true) to 588 (if believed), `new_customer_orders` from 2349 (true) to 2342 (if believed), `new_customer_product_sales` from 508599.24 (true) to 509878.18 (if believed), `returning_customer_product_sales` from 95365.3 (true) to 94086.36 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `new_customers` from 2232 (true) to 2264 (if believed), `returning_customers` from 598 (true) to 630 (if believed), `new_customer_orders` from 2349 (true) to 2385 (if believed), `new_customer_product_sales` from 508599.24 (true) to 506794.99 (if believed), `returning_customer_product_sales` from 95365.3 (true) to 97169.55 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948
- **order_count** moves `new_customers` from 2232 (true) to 2170 (if believed), `returning_customers` from 598 (true) to 660 (if believed), `new_customer_orders` from 2349 (true) to 2287 (if believed), `new_customer_product_sales` from 508599.24 (true) to 498203.22 (if believed), `returning_customer_product_sales` from 95365.3 (true) to 105761.32 (if believed)
  Orders in this store that carry it (first 12): #2634, #2636, #2639, #2647, #2654, #2659, #2661, #2691, #2701, #2703, #2717, #2730

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1006_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 2344
- `returning_customers`: 736
- `new_customer_orders`: 2427
- `new_customer_product_sales`: 217437.78
- `returning_customer_product_sales`: 68203.33

## What moves the answer

- **store_time** moves `new_customers` from 2344 (true) to 2341 (if believed), `returning_customers` from 736 (true) to 741 (if believed), `new_customer_orders` from 2427 (true) to 2425 (if believed), `new_customer_product_sales` from 217437.78 (true) to 218655.07 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 68183.47 (if believed)
- **cancel_refund** moves `new_customers` from 2344 (true) to 2345 (if believed), `returning_customers` from 736 (true) to 738 (if believed), `new_customer_orders` from 2427 (true) to 2430 (if believed), `new_customer_product_sales` from 217437.78 (true) to 217237.83 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 68403.28 (if believed)
  Orders in this store that carry it (first 12): #7853, #8106, #8544, #8941, #8958, #10071, #10732, #11113, #11236, #11279, #11423, #11457
- **kept_refund** moves `new_customer_product_sales` from 217437.78 (true) to 217336.58 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 68148.93 (if believed)
  Orders in this store that carry it (first 12): #7793, #8164, #8815, #9889, #9933, #10430, #11478, #13428, #13828, #14458, #14515, #15338
- **return_status** moves `new_customer_product_sales` from 217437.78 (true) to 217543.39 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 68210.71 (if believed)
  Orders in this store that carry it (first 12): #6498, #7793, #7899, #8002, #8164, #8300, #8815, #9151, #9319, #9392, #9452, #9494
- **no_feed** moves `new_customers` from 2344 (true) to 2335 (if believed), `returning_customers` from 736 (true) to 709 (if believed), `new_customer_orders` from 2427 (true) to 2418 (if believed), `new_customer_product_sales` from 217437.78 (true) to 219053.13 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 66533.58 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `new_customers` from 2344 (true) to 2372 (if believed), `returning_customers` from 736 (true) to 769 (if believed), `new_customer_orders` from 2427 (true) to 2472 (if believed), `new_customer_product_sales` from 217437.78 (true) to 216462.33 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 69178.78 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340
- **order_count** moves `new_customers` from 2344 (true) to 2313 (if believed), `returning_customers` from 736 (true) to 767 (if believed), `new_customer_orders` from 2427 (true) to 2395 (if believed), `new_customer_product_sales` from 217437.78 (true) to 214260.69 (if believed), `returning_customer_product_sales` from 68203.33 (true) to 71380.42 (if believed)
  Orders in this store that carry it (first 12): #7128, #7894, #8901, #9142, #9279, #9711, #10131, #10971, #11585, #11614, #12547, #12911

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

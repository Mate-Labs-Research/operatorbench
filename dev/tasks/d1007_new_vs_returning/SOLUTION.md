# Solution note: d1007_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 3410
- `returning_customers`: 1090
- `new_customer_orders`: 3579
- `new_customer_product_sales`: 254565.95
- `returning_customer_product_sales`: 80672.11

## What moves the answer

- **addon** moves `new_customer_product_sales` from 254565.95 (true) to 254648.34 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 80687.32 (if believed)
  Orders in this store that carry it (first 4): #4662, #20115, #21790, #23673
- **store_time** moves `new_customers` from 3410 (true) to 3360 (if believed), `returning_customers` from 1090 (true) to 1082 (if believed), `new_customer_orders` from 3579 (true) to 3523 (if believed), `new_customer_product_sales` from 254565.95 (true) to 251204.24 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 79832.57 (if believed)
- **cancel_refund** moves `new_customers` from 3410 (true) to 3411 (if believed), `new_customer_orders` from 3579 (true) to 3580 (if believed)
  Orders in this store that carry it (first 7): #2510, #10357, #12127, #13144, #16841, #19349, #22140
- **kept_refund** moves `new_customer_product_sales` from 254565.95 (true) to 254285.65 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 80594.14 (if believed)
  Orders in this store that carry it (first 12): #1809, #1921, #2460, #2526, #2649, #2705, #2748, #2798, #3012, #3039, #3178, #3462
- **return_status** moves `new_customer_product_sales` from 254565.95 (true) to 255540.83 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 81308.73 (if believed)
  Orders in this store that carry it (first 12): #1809, #1921, #1962, #2001, #2037, #2132, #2139, #2437, #2460, #2526, #2571, #2649
- **no_feed** moves `new_customers` from 3410 (true) to 3411 (if believed), `returning_customers` from 1090 (true) to 1089 (if believed), `new_customer_orders` from 3579 (true) to 3580 (if believed), `new_customer_product_sales` from 254565.95 (true) to 254582.1 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 80655.96 (if believed)
  Orders in this store that carry it (first 12): #1858, #2116, #3549, #3957, #4174, #4221, #4437, #5653, #6882, #7973, #9362, #9556
- **paid_status** moves `new_customers` from 3410 (true) to 3473 (if believed), `returning_customers` from 1090 (true) to 1187 (if believed), `new_customer_orders` from 3579 (true) to 3670 (if believed), `new_customer_product_sales` from 254565.95 (true) to 253090.04 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 82148.02 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438
- **order_count** moves `new_customers` from 3410 (true) to 3558 (if believed), `returning_customers` from 1090 (true) to 942 (if believed), `new_customer_orders` from 3579 (true) to 3735 (if believed), `new_customer_product_sales` from 254565.95 (true) to 266564.74 (if believed), `returning_customer_product_sales` from 80672.11 (true) to 68673.32 (if believed)
  Orders in this store that carry it (first 12): #1794, #1803, #1811, #1818, #1820, #1821, #1823, #1832, #1833, #1834, #1841, #1843

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

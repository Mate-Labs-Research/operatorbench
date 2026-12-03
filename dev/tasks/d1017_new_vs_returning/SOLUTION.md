# Solution note: d1017_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2263
- `returning_customers`: 665
- `new_customer_orders`: 2378
- `new_customer_product_sales`: 1580695.6
- `returning_customer_product_sales`: 362538.09

## What moves the answer

- **failed_refund** moves `new_customer_product_sales` from 1580695.6 (true) to 1579517.32 (if believed)
  Orders in this store that carry it (first 12): AC-3875, AC-4091, AC-5819, AC-7225, AC-10038, AC-11239, AC-12785, AC-15706, AC-15714, AC-16216, AC-17839, AC-19553
- **store_time** moves `new_customers` from 2263 (true) to 2253 (if believed), `returning_customers` from 665 (true) to 671 (if believed), `new_customer_orders` from 2378 (true) to 2368 (if believed), `new_customer_product_sales` from 1580695.6 (true) to 1591193.61 (if believed), `returning_customer_product_sales` from 362538.09 (true) to 367186.18 (if believed)
- **cancel_refund** moves `new_customers` from 2263 (true) to 2264 (if believed), `new_customer_orders` from 2378 (true) to 2379 (if believed)
  Orders in this store that carry it (first 8): AC-8029, AC-8813, AC-11632, AC-15310, AC-21542, AC-22920, AC-27639, AC-28033
- **kept_refund** moves `new_customer_product_sales` from 1580695.6 (true) to 1578687.6 (if believed), `returning_customer_product_sales` from 362538.09 (true) to 362046.34 (if believed)
  Orders in this store that carry it (first 12): AC-3971, AC-4091, AC-4338, AC-5029, AC-5538, AC-5615, AC-5799, AC-5984, AC-6567, AC-6666, AC-7564, AC-7868
- **return_status** moves `new_customer_product_sales` from 1580695.6 (true) to 1578687.6 (if believed), `returning_customer_product_sales` from 362538.09 (true) to 362046.34 (if believed)
  Orders in this store that carry it (first 12): AC-3971, AC-4091, AC-4338, AC-5029, AC-5538, AC-5615, AC-5799, AC-5984, AC-6567, AC-6666, AC-7564, AC-7868
- **no_feed** moves `new_customers` from 2263 (true) to 2224 (if believed), `returning_customers` from 665 (true) to 636 (if believed), `new_customer_orders` from 2378 (true) to 2332 (if believed), `new_customer_product_sales` from 1580695.6 (true) to 1575150.47 (if believed), `returning_customer_product_sales` from 362538.09 (true) to 356223.57 (if believed)
  Orders in this store that carry it (first 12): AC-1945, AC-1947, AC-1948, AC-1949, AC-1950, AC-1951, AC-1952, AC-2628, AC-2769, AC-3838, AC-3839, AC-3846
- **paid_status** moves `returning_customers` from 665 (true) to 709 (if believed), `new_customer_orders` from 2378 (true) to 2399 (if believed)
  Orders in this store that carry it (first 12): AC-3835, AC-3898, AC-3908, AC-3913, AC-3919, AC-3940, AC-3997, AC-4029, AC-4064, AC-4073, AC-4078, AC-4080
- **order_count** moves `new_customers` from 2263 (true) to 1747 (if believed), `returning_customers` from 665 (true) to 1181 (if believed), `new_customer_orders` from 2378 (true) to 1830 (if believed), `new_customer_product_sales` from 1580695.6 (true) to 1220959.71 (if believed), `returning_customer_product_sales` from 362538.09 (true) to 722273.98 (if believed)
  Orders in this store that carry it (first 12): AC-1946, AC-1951, AC-1955, AC-1963, AC-1965, AC-1966, AC-1967, AC-1972, AC-1973, AC-1977, AC-1980, AC-1981

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

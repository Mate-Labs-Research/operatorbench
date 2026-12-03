# Solution note: d1010_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1892
- `returning_customers`: 602
- `new_customer_orders`: 1988
- `new_customer_product_sales`: 141897.08
- `returning_customer_product_sales`: 44578.47

## What moves the answer

- **store_time** moves `new_customers` from 1892 (true) to 1890 (if believed), `returning_customers` from 602 (true) to 600 (if believed), `new_customer_product_sales` from 141897.08 (true) to 141837.58 (if believed), `returning_customer_product_sales` from 44578.47 (true) to 44591.07 (if believed)
- **cancel_refund** moves `new_customers` from 1892 (true) to 1893 (if believed), `new_customer_orders` from 1988 (true) to 1989 (if believed)
  Orders in this store that carry it (first 12): JUN7523, JUN8079, JUN8965, JUN9789, JUN10718, JUN11155, JUN12081, JUN15060, JUN17802, JUN17960, JUN18300, JUN19404
- **kept_refund** moves `new_customer_product_sales` from 141897.08 (true) to 141831.08 (if believed)
  Orders in this store that carry it (first 4): JUN4648, JUN13953, JUN21124, JUN24267
- **return_status** moves `new_customer_product_sales` from 141897.08 (true) to 142753.48 (if believed), `returning_customer_product_sales` from 44578.47 (true) to 44814.1 (if believed)
  Orders in this store that carry it (first 12): JUN4707, JUN5509, JUN5531, JUN5765, JUN6041, JUN6587, JUN7235, JUN7281, JUN7356, JUN7368, JUN7494, JUN8080
- **no_feed** moves `new_customers` from 1892 (true) to 1887 (if believed), `returning_customers` from 602 (true) to 596 (if believed), `new_customer_orders` from 1988 (true) to 1980 (if believed), `new_customer_product_sales` from 141897.08 (true) to 141873.58 (if believed), `returning_customer_product_sales` from 44578.47 (true) to 44408.47 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `new_customers` from 1892 (true) to 1919 (if believed), `returning_customers` from 602 (true) to 634 (if believed), `new_customer_orders` from 1988 (true) to 2029 (if believed), `new_customer_product_sales` from 141897.08 (true) to 141520.28 (if believed), `returning_customer_product_sales` from 44578.47 (true) to 44955.27 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269
- **order_count** moves `new_customers` from 1892 (true) to 1881 (if believed), `returning_customers` from 602 (true) to 613 (if believed), `new_customer_orders` from 1988 (true) to 1978 (if believed), `new_customer_product_sales` from 141897.08 (true) to 141433.28 (if believed), `returning_customer_product_sales` from 44578.47 (true) to 45042.27 (if believed)
  Orders in this store that carry it (first 12): JUN4470, JUN4487, JUN4493, JUN4498, JUN4501, JUN4600, JUN4621, JUN4627, JUN4684, JUN4742, JUN4760, JUN4828

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

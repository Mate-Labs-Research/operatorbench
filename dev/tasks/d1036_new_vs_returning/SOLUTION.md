# Solution note: d1036_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 1783
- `returning_customers`: 459
- `new_customer_orders`: 1935
- `new_customer_product_sales`: 245206.34
- `returning_customer_product_sales`: 59385.45

## What moves the answer

- **store_time** moves `new_customers` from 1783 (true) to 1784 (if believed), `returning_customers` from 459 (true) to 457 (if believed), `new_customer_orders` from 1935 (true) to 1934 (if believed), `new_customer_product_sales` from 245206.34 (true) to 244932.83 (if believed), `returning_customer_product_sales` from 59385.45 (true) to 59373.95 (if believed)
- **cancel_refund** moves `returning_customers` from 459 (true) to 460 (if believed)
  Orders in this store that carry it (first 12): CC4696, CC5552, CC5631, CC7916, CC8566, CC8942, CC9051, CC11774, CC17084, CC20450, CC21671, CC26840
- **kept_refund** moves `new_customer_product_sales` from 245206.34 (true) to 244505.04 (if believed), `returning_customer_product_sales` from 59385.45 (true) to 59271.45 (if believed)
  Orders in this store that carry it (first 12): CC4058, CC5358, CC5635, CC5689, CC5869, CC5918, CC7378, CC7568, CC7837, CC8291, CC9540, CC9698
- **return_status** moves `new_customer_product_sales` from 245206.34 (true) to 244505.04 (if believed), `returning_customer_product_sales` from 59385.45 (true) to 59271.45 (if believed)
  Orders in this store that carry it (first 12): CC4058, CC5358, CC5635, CC5689, CC5869, CC5918, CC7378, CC7568, CC7837, CC8291, CC9540, CC9698
- **no_feed** moves `new_customers` from 1783 (true) to 1782 (if believed), `new_customer_orders` from 1935 (true) to 1934 (if believed)
  Orders in this store that carry it (first 12): CC3692, CC3810, CC4144, CC4171, CC4460, CC4474, CC4496, CC4506, CC4693, CC4717, CC4883, CC5063
- **paid_status** moves `returning_customers` from 459 (true) to 469 (if believed), `new_customer_orders` from 1935 (true) to 1938 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4476, CC5142, CC5448, CC5912, CC6048, CC6051, CC6924, CC7233, CC7424, CC7497
- **order_count** moves `new_customers` from 1783 (true) to 1475 (if believed), `returning_customers` from 459 (true) to 767 (if believed), `new_customer_orders` from 1935 (true) to 1606 (if believed), `new_customer_product_sales` from 245206.34 (true) to 197463.25 (if believed), `returning_customer_product_sales` from 59385.45 (true) to 107128.54 (if believed)
  Orders in this store that carry it (first 12): CC3292, CC3293, CC3296, CC3305, CC3307, CC3310, CC3313, CC3314, CC3316, CC3318, CC3323, CC3326

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

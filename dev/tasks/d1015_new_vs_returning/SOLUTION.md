# Solution note: d1015_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2178
- `returning_customers`: 1999
- `new_customer_orders`: 2288
- `new_customer_product_sales`: 156943.29
- `returning_customer_product_sales`: 86545.05

## What moves the answer

- **failed_refund** moves `new_customer_product_sales` from 156943.29 (true) to 156920.29 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 86525.25 (if believed)
  Orders in this store that carry it (first 6): #6799, #13872, #20086, #21938, #24458, #28769
- **store_time** moves `new_customers` from 2178 (true) to 2173 (if believed), `returning_customers` from 1999 (true) to 1985 (if believed), `new_customer_orders` from 2288 (true) to 2291 (if believed), `new_customer_product_sales` from 156943.29 (true) to 159306.41 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 85906.13 (if believed)
- **cancel_refund** moves `new_customers` from 2178 (true) to 2181 (if believed), `returning_customers` from 1999 (true) to 2003 (if believed), `new_customer_orders` from 2288 (true) to 2291 (if believed)
  Orders in this store that carry it (first 12): #5739, #6031, #6708, #7560, #7649, #7783, #8137, #8456, #9389, #9758, #9796, #10066
- **kept_refund** moves `new_customer_product_sales` from 156943.29 (true) to 156822.92 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 86438.67 (if believed)
  Orders in this store that carry it (first 12): #5699, #5875, #5930, #6210, #6836, #7388, #7722, #7775, #8312, #8436, #8679, #8872
- **return_status** moves `new_customer_product_sales` from 156943.29 (true) to 156822.92 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 86438.67 (if believed)
  Orders in this store that carry it (first 12): #5699, #5875, #5930, #6210, #6836, #7388, #7722, #7775, #8312, #8436, #8679, #8872
- **no_feed** moves `new_customers` from 2178 (true) to 2011 (if believed), `returning_customers` from 1999 (true) to 1695 (if believed), `new_customer_orders` from 2288 (true) to 2100 (if believed), `new_customer_product_sales` from 156943.29 (true) to 160452.01 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 82871.31 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `new_customer_orders` from 2288 (true) to 2289 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755
- **order_count** moves `new_customers` from 2178 (true) to 2168 (if believed), `returning_customers` from 1999 (true) to 2009 (if believed), `new_customer_orders` from 2288 (true) to 2273 (if believed), `new_customer_product_sales` from 156943.29 (true) to 156761.56 (if believed), `returning_customer_product_sales` from 86545.05 (true) to 86726.78 (if believed)
  Orders in this store that carry it (first 12): #5713, #5985, #6273, #6756, #6871, #7457, #7776, #8155, #8183, #8267, #8376, #8417

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

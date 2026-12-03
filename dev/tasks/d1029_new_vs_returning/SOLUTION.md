# Solution note: d1029_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1061
- `returning_customers`: 284
- `new_customer_orders`: 1136
- `new_customer_product_sales`: 108688.7
- `returning_customer_product_sales`: 36644.62

## What moves the answer

- **store_time** moves `new_customers` from 1061 (true) to 1062 (if believed), `returning_customers` from 284 (true) to 286 (if believed), `new_customer_orders` from 1136 (true) to 1134 (if believed), `new_customer_product_sales` from 108688.7 (true) to 108157.41 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36674.45 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 108688.7 (true) to 108207.32 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36356.66 (if believed)
  Orders in this store that carry it (first 12): #9353, #9418, #9422, #9501, #9504, #9565, #9732, #9793, #9810, #9881, #9883, #10027
- **return_status** moves `new_customer_product_sales` from 108688.7 (true) to 108311.05 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36356.66 (if believed)
  Orders in this store that carry it (first 12): #9353, #9418, #9422, #9501, #9504, #9565, #9732, #9758, #9793, #9802, #9810, #9881
- **no_feed** moves `new_customers` from 1061 (true) to 1050 (if believed), `returning_customers` from 284 (true) to 280 (if believed), `new_customer_orders` from 1136 (true) to 1123 (if believed), `new_customer_product_sales` from 108688.7 (true) to 108715.69 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36617.63 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `new_customers` from 1061 (true) to 1079 (if believed), `returning_customers` from 284 (true) to 292 (if believed), `new_customer_orders` from 1136 (true) to 1165 (if believed), `new_customer_product_sales` from 108688.7 (true) to 108503.22 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36830.1 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289
- **order_count** moves `new_customers` from 1061 (true) to 1053 (if believed), `returning_customers` from 284 (true) to 292 (if believed), `new_customer_orders` from 1136 (true) to 1129 (if believed), `new_customer_product_sales` from 108688.7 (true) to 108642.72 (if believed), `returning_customer_product_sales` from 36644.62 (true) to 36690.6 (if believed)
  Orders in this store that carry it (first 12): #9438, #9458, #9523, #9679, #9695, #9720, #9798, #9863, #9866, #9879, #9927, #9939

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

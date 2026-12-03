# Solution note: d1020_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 3617
- `returning_customers`: 1153
- `new_customer_orders`: 3806
- `new_customer_product_sales`: 407936.03
- `returning_customer_product_sales`: 134524.67

## What moves the answer

- **store_time** moves `new_customers` from 3617 (true) to 3635 (if believed), `returning_customers` from 1153 (true) to 1160 (if believed), `new_customer_orders` from 3806 (true) to 3827 (if believed), `new_customer_product_sales` from 407936.03 (true) to 410660.22 (if believed), `returning_customer_product_sales` from 134524.67 (true) to 135249.71 (if believed)
- **cancel_refund** moves `returning_customers` from 1153 (true) to 1158 (if believed), `new_customer_orders` from 3806 (true) to 3807 (if believed), `new_customer_product_sales` from 407936.03 (true) to 407665.67 (if believed), `returning_customer_product_sales` from 134524.67 (true) to 134795.03 (if believed)
  Orders in this store that carry it (first 12): #5987, #6685, #6996, #7181, #7352, #7608, #8894, #9316, #9491, #9968, #11798, #12678
- **paid_status** moves `returning_customers` from 1153 (true) to 1180 (if believed), `new_customer_orders` from 3806 (true) to 3823 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699
- **order_count** moves `new_customers` from 3617 (true) to 3583 (if believed), `returning_customers` from 1153 (true) to 1187 (if believed), `new_customer_orders` from 3806 (true) to 3771 (if believed), `new_customer_product_sales` from 407936.03 (true) to 405322.94 (if believed), `returning_customer_product_sales` from 134524.67 (true) to 137137.76 (if believed)
  Orders in this store that carry it (first 12): #4029, #4047, #4049, #4050, #4054, #4062, #4063, #4093, #4126, #4127, #4129, #4163

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

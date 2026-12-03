# Solution note: d1040_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 184
- `returning_customers`: 43
- `new_customer_orders`: 188
- `new_customer_product_sales`: 19530.91
- `returning_customer_product_sales`: 2862.88

## What moves the answer

- **store_time** moves `new_customers` from 184 (true) to 182 (if believed), `returning_customers` from 43 (true) to 42 (if believed), `new_customer_orders` from 188 (true) to 185 (if believed), `new_customer_product_sales` from 19530.91 (true) to 19313.53 (if believed), `returning_customer_product_sales` from 2862.88 (true) to 2793.93 (if believed)
- **test_flag** moves `returning_customers` from 43 (true) to 44 (if believed), `returning_customer_product_sales` from 2862.88 (true) to 2882.87 (if believed)
  Orders in this store that carry it (first 12): 9299, 9444, 9589, 10009, 10062, 10086, 10178, 10317, 10416, 10777, 10799, 10944
- **kept_refund** moves `new_customer_product_sales` from 19530.91 (true) to 19501.91 (if believed)
  Orders in this store that carry it (first 6): 9122, 9287, 9474, 9928, 10234, 10653
- **return_status** moves `new_customer_product_sales` from 19530.91 (true) to 19818.46 (if believed), `returning_customer_product_sales` from 2862.88 (true) to 2894.88 (if believed)
  Orders in this store that carry it (first 12): 9110, 9148, 9192, 9204, 9250, 9265, 9301, 9311, 9329, 9349, 9375, 9430
- **order_count** moves `new_customers` from 184 (true) to 144 (if believed), `returning_customers` from 43 (true) to 83 (if believed), `new_customer_orders` from 188 (true) to 148 (if believed), `new_customer_product_sales` from 19530.91 (true) to 15253.36 (if believed), `returning_customer_product_sales` from 2862.88 (true) to 7140.43 (if believed)
  Orders in this store that carry it (first 12): 9107, 9109, 9116, 9122, 9126, 9134, 9138, 9141, 9151, 9158, 9161, 9163

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

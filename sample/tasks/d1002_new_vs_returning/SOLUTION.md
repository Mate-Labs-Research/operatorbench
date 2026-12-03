# Solution note: d1002_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 889
- `returning_customers`: 2048
- `new_customer_orders`: 925
- `new_customer_product_sales`: 48660.13
- `returning_customer_product_sales`: 108012.51

## What moves the answer

- **failed_refund** moves `new_customer_product_sales` from 48660.13 (true) to 48650.23 (if believed)
  Orders in this store that carry it (first 3): #10746, #18163, #23349
- **store_time** moves `new_customers` from 889 (true) to 897 (if believed), `returning_customers` from 2048 (true) to 2038 (if believed), `new_customer_orders` from 925 (true) to 943 (if believed), `new_customer_product_sales` from 48660.13 (true) to 49411.47 (if believed), `returning_customer_product_sales` from 108012.51 (true) to 107582.94 (if believed)
- **cancel_refund** moves `returning_customers` from 2048 (true) to 2050 (if believed), `new_customer_product_sales` from 48660.13 (true) to 48546.73 (if believed), `returning_customer_product_sales` from 108012.51 (true) to 108125.91 (if believed)
  Orders in this store that carry it (first 12): #7229, #7909, #8374, #8435, #9199, #9436, #9889, #10091, #10234, #10808, #10948, #11165
- **paid_status** moves `new_customers` from 889 (true) to 1062 (if believed), `returning_customers` from 2048 (true) to 2143 (if believed), `new_customer_orders` from 925 (true) to 1112 (if believed), `new_customer_product_sales` from 48660.13 (true) to 46006.44 (if believed), `returning_customer_product_sales` from 108012.51 (true) to 110666.2 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912
- **order_count** moves `new_customers` from 889 (true) to 582 (if believed), `returning_customers` from 2048 (true) to 2355 (if believed), `new_customer_orders` from 925 (true) to 616 (if believed), `new_customer_product_sales` from 48660.13 (true) to 32577.96 (if believed), `returning_customer_product_sales` from 108012.51 (true) to 124094.68 (if believed)
  Orders in this store that carry it (first 12): #6871, #6872, #6874, #6875, #6876, #6877, #6879, #6881, #6886, #6889, #6893, #6895

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

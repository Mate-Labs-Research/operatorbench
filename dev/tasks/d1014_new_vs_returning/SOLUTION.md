# Solution note: d1014_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 3157
- `returning_customers`: 945
- `new_customer_orders`: 3282
- `new_customer_product_sales`: 471445.65
- `returning_customer_product_sales`: 152797.16

## What moves the answer

- **store_time** moves `new_customers` from 3157 (true) to 3146 (if believed), `returning_customers` from 945 (true) to 947 (if believed), `new_customer_orders` from 3282 (true) to 3272 (if believed), `new_customer_product_sales` from 471445.65 (true) to 469960.98 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 152742.3 (if believed)
- **cancel_refund** moves `new_customers` from 3157 (true) to 3158 (if believed), `new_customer_orders` from 3282 (true) to 3284 (if believed)
  Orders in this store that carry it (first 12): #1542, #2062, #4403, #4613, #4721, #4933, #6741, #7638, #7887, #8278, #9943, #10017
- **kept_refund** moves `new_customer_product_sales` from 471445.65 (true) to 470914.77 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 152666.16 (if believed)
  Orders in this store that carry it (first 12): #1507, #1896, #2622, #3252, #3375, #3411, #3493, #4375, #4994, #5896, #6347, #6426
- **return_status** moves `new_customer_product_sales` from 471445.65 (true) to 470914.77 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 152768.17 (if believed)
  Orders in this store that carry it (first 12): #1507, #1896, #2622, #3252, #3375, #3411, #3493, #4375, #4994, #5896, #6152, #6213
- **no_feed** moves `new_customers` from 3157 (true) to 3165 (if believed), `returning_customers` from 945 (true) to 927 (if believed), `new_customer_orders` from 3282 (true) to 3291 (if believed), `new_customer_product_sales` from 471445.65 (true) to 473547.98 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 150262.38 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `new_customers` from 3157 (true) to 3452 (if believed), `returning_customers` from 945 (true) to 1117 (if believed), `new_customer_orders` from 3282 (true) to 3609 (if believed), `new_customer_product_sales` from 471445.65 (true) to 463221.09 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 161021.72 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405
- **order_count** moves `new_customers` from 3157 (true) to 3225 (if believed), `returning_customers` from 945 (true) to 877 (if believed), `new_customer_orders` from 3282 (true) to 3354 (if believed), `new_customer_product_sales` from 471445.65 (true) to 485422.54 (if believed), `returning_customer_product_sales` from 152797.16 (true) to 138820.27 (if believed)
  Orders in this store that carry it (first 12): #1179, #1185, #1200, #1205, #1219, #1237, #1261, #1283, #1288, #1295, #1300, #1304

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

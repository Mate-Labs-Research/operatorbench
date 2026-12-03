# Solution note: d1035_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 3125
- `returning_customers`: 1015
- `new_customer_orders`: 3265
- `new_customer_product_sales`: 4353825.64 (also accepted: [4354276.12])
- `returning_customer_product_sales`: 1374148.95

## What moves the answer

- **addon** moves `new_customer_product_sales` from 4353825.64 (true) to 4354276.12 (if believed)
  Orders in this store that carry it (first 4): #17936, #23400, #24155, #29812
- **store_time** moves `new_customers` from 3125 (true) to 3128 (if believed), `returning_customers` from 1015 (true) to 1014 (if believed), `new_customer_orders` from 3265 (true) to 3272 (if believed), `new_customer_product_sales` from 4353825.64 (true) to 4363988.41 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1375670.25 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 4353825.64 (true) to 4351281.95 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1373822.29 (if believed)
  Orders in this store that carry it (first 12): #8604, #8856, #8857, #8882, #8954, #8966, #9030, #9522, #9597, #9651, #9948, #9964
- **return_status** moves `new_customer_product_sales` from 4353825.64 (true) to 4360224.9 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1383360.42 (if believed)
  Orders in this store that carry it (first 12): #8418, #8423, #8604, #8791, #8856, #8857, #8882, #8954, #8966, #8986, #9030, #9257
- **no_feed** moves `new_customers` from 3125 (true) to 3136 (if believed), `returning_customers` from 1015 (true) to 981 (if believed), `new_customer_orders` from 3265 (true) to 3273 (if believed), `new_customer_product_sales` from 4353825.64 (true) to 4386485.34 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1341489.25 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `new_customers` from 3125 (true) to 3162 (if believed), `returning_customers` from 1015 (true) to 1041 (if believed), `new_customer_orders` from 3265 (true) to 3309 (if believed), `new_customer_product_sales` from 4353825.64 (true) to 4336075.29 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1391899.3 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631
- **order_count** moves `new_customers` from 3125 (true) to 3001 (if believed), `returning_customers` from 1015 (true) to 1139 (if believed), `new_customer_orders` from 3265 (true) to 3134 (if believed), `new_customer_product_sales` from 4353825.64 (true) to 4150281.01 (if believed), `returning_customer_product_sales` from 1374148.95 (true) to 1577693.58 (if believed)
  Orders in this store that carry it (first 12): #8516, #8570, #8586, #8637, #8639, #8645, #8658, #8688, #8718, #8726, #8792, #8817

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

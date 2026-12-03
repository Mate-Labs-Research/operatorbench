# Solution note: d1039_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 1711
- `returning_customers`: 2923
- `new_customer_orders`: 1779
- `new_customer_product_sales`: 117648.71
- `returning_customer_product_sales`: 209167.1

## What moves the answer

- **addon** moves `new_customer_product_sales` from 117648.71 (true) to 117679.87 (if believed)
  Orders in this store that carry it (first 2): #22038, #25106
- **store_time** moves `new_customers` from 1711 (true) to 1691 (if believed), `returning_customers` from 2923 (true) to 2916 (if believed), `new_customer_orders` from 1779 (true) to 1763 (if believed), `new_customer_product_sales` from 117648.71 (true) to 116489.09 (if believed), `returning_customer_product_sales` from 209167.1 (true) to 208543.7 (if believed)
- **cancel_refund** moves `new_customers` from 1711 (true) to 1712 (if believed), `returning_customers` from 2923 (true) to 2924 (if believed), `new_customer_orders` from 1779 (true) to 1780 (if believed)
  Orders in this store that carry it (first 5): #7441, #18885, #26125, #27007, #28207
- **kept_refund** moves `new_customer_product_sales` from 117648.71 (true) to 117602.46 (if believed)
  Orders in this store that carry it (first 12): #7767, #7933, #7947, #8584, #8825, #9477, #10009, #10306, #10308, #11012, #12210, #12894
- **return_status** moves `new_customer_product_sales` from 117648.71 (true) to 118528.63 (if believed), `returning_customer_product_sales` from 209167.1 (true) to 212210.18 (if believed)
  Orders in this store that carry it (first 12): #7130, #7134, #7152, #7165, #7169, #7186, #7205, #7208, #7231, #7266, #7280, #7282
- **no_feed** moves `new_customers` from 1711 (true) to 1713 (if believed), `returning_customers` from 2923 (true) to 2921 (if believed), `new_customer_orders` from 1779 (true) to 1781 (if believed), `new_customer_product_sales` from 117648.71 (true) to 117735.93 (if believed), `returning_customer_product_sales` from 209167.1 (true) to 209079.88 (if believed)
  Orders in this store that carry it (first 12): #7056, #7073, #7093, #7273, #7402, #7445, #7451, #7458, #7508, #7577, #7591, #7643
- **paid_status** moves `new_customers` from 1711 (true) to 1834 (if believed), `returning_customers` from 2923 (true) to 3003 (if believed), `new_customer_orders` from 1779 (true) to 1921 (if believed), `new_customer_product_sales` from 117648.71 (true) to 114774.83 (if believed), `returning_customer_product_sales` from 209167.1 (true) to 212040.98 (if believed)
  Orders in this store that carry it (first 12): #7061, #7076, #7078, #7088, #7100, #7102, #7113, #7124, #7147, #7184, #7193, #7204
- **order_count** moves `new_customers` from 1711 (true) to 1651 (if believed), `returning_customers` from 2923 (true) to 2983 (if believed), `new_customer_orders` from 1779 (true) to 1718 (if believed), `new_customer_product_sales` from 117648.71 (true) to 113993.42 (if believed), `returning_customer_product_sales` from 209167.1 (true) to 212822.39 (if believed)
  Orders in this store that carry it (first 12): #7049, #7051, #7054, #7056, #7065, #7071, #7098, #7129, #7269, #7391, #7678, #7775

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

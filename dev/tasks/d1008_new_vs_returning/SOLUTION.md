# Solution note: d1008_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 1503
- `returning_customers`: 489
- `new_customer_orders`: 1626
- `new_customer_product_sales`: 223402.2
- `returning_customer_product_sales`: 71026.44

## What moves the answer

- **imported** moves `new_customers` from 1503 (true) to 1504 (if believed), `returning_customers` from 489 (true) to 487 (if believed), `new_customer_orders` from 1626 (true) to 1628 (if believed), `new_customer_product_sales` from 223402.2 (true) to 223455.73 (if believed), `returning_customer_product_sales` from 71026.44 (true) to 70651.84 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `new_customers` from 1503 (true) to 1504 (if believed), `returning_customers` from 489 (true) to 481 (if believed), `new_customer_orders` from 1626 (true) to 1631 (if believed), `new_customer_product_sales` from 223402.2 (true) to 223232.85 (if believed), `returning_customer_product_sales` from 71026.44 (true) to 68984.89 (if believed)
- **cancel_refund** moves `new_customers` from 1503 (true) to 1505 (if believed), `new_customer_orders` from 1626 (true) to 1628 (if believed)
  Orders in this store that carry it (first 12): #9228, #11691, #13216, #14169, #14807, #14916, #15459, #17035, #20338, #22297, #22885, #27875
- **kept_refund** moves `new_customer_product_sales` from 223402.2 (true) to 221776.75 (if believed), `returning_customer_product_sales` from 71026.44 (true) to 70158.68 (if believed)
  Orders in this store that carry it (first 12): #9230, #9294, #9459, #9460, #9601, #9691, #9727, #9740, #9762, #9832, #9874, #9989
- **return_status** moves `new_customer_product_sales` from 223402.2 (true) to 285784.53 (if believed), `returning_customer_product_sales` from 71026.44 (true) to 88981.21 (if believed)
  Orders in this store that carry it (first 12): #9229, #9242, #9251, #9257, #9262, #9296, #9300, #9302, #9305, #9318, #9320, #9322
- **no_feed** moves `new_customers` from 1503 (true) to 1501 (if believed), `new_customer_orders` from 1626 (true) to 1624 (if believed)
  Orders in this store that carry it (first 12): #9598, #9615, #9685, #9804, #10036, #10574, #10806, #10953, #12169, #12733, #12870, #13019
- **paid_status** moves `new_customers` from 1503 (true) to 1512 (if believed), `returning_customers` from 489 (true) to 496 (if believed), `new_customer_orders` from 1626 (true) to 1646 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435
- **order_count** moves `new_customers` from 1503 (true) to 1509 (if believed), `returning_customers` from 489 (true) to 483 (if believed), `new_customer_orders` from 1626 (true) to 1632 (if believed), `new_customer_product_sales` from 223402.2 (true) to 224127.79 (if believed), `returning_customer_product_sales` from 71026.44 (true) to 70300.85 (if believed)
  Orders in this store that carry it (first 12): #9287, #9321, #9335, #9347, #9359, #9377, #9380, #9385, #9386, #9405, #9415, #9417

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

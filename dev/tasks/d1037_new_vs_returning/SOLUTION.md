# Solution note: d1037_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1649
- `returning_customers`: 422
- `new_customer_orders`: 1811
- `new_customer_product_sales`: 286127.98
- `returning_customer_product_sales`: 78008.53

## What moves the answer

- **store_time** moves `new_customers` from 1649 (true) to 1646 (if believed), `returning_customers` from 422 (true) to 417 (if believed), `new_customer_orders` from 1811 (true) to 1800 (if believed), `new_customer_product_sales` from 286127.98 (true) to 285675.26 (if believed), `returning_customer_product_sales` from 78008.53 (true) to 75956.34 (if believed)
- **cancel_refund** moves `new_customers` from 1649 (true) to 1651 (if believed), `new_customer_orders` from 1811 (true) to 1814 (if believed)
  Orders in this store that carry it (first 12): WS-5921, WS-6321, WS-6612, WS-9829, WS-9865, WS-10031, WS-11795, WS-12189, WS-12434, WS-13858, WS-13898, WS-15306
- **kept_refund** moves `new_customer_product_sales` from 286127.98 (true) to 285500.61 (if believed), `returning_customer_product_sales` from 78008.53 (true) to 77681.07 (if believed)
  Orders in this store that carry it (first 12): WS-5499, WS-5507, WS-5636, WS-5722, WS-5896, WS-6051, WS-6115, WS-6302, WS-7310, WS-7823, WS-8098, WS-8123
- **return_status** moves `new_customer_product_sales` from 286127.98 (true) to 285500.61 (if believed), `returning_customer_product_sales` from 78008.53 (true) to 77681.07 (if believed)
  Orders in this store that carry it (first 12): WS-5499, WS-5507, WS-5636, WS-5722, WS-5896, WS-6051, WS-6115, WS-6302, WS-7310, WS-7823, WS-8098, WS-8123
- **no_feed** moves `new_customers` from 1649 (true) to 1646 (if believed), `returning_customers` from 422 (true) to 421 (if believed), `new_customer_orders` from 1811 (true) to 1808 (if believed), `returning_customer_product_sales` from 78008.53 (true) to 77923.54 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `returning_customers` from 422 (true) to 476 (if believed), `new_customer_orders` from 1811 (true) to 1832 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848
- **order_count** moves `new_customers` from 1649 (true) to 1378 (if believed), `returning_customers` from 422 (true) to 693 (if believed), `new_customer_orders` from 1811 (true) to 1513 (if believed), `new_customer_product_sales` from 286127.98 (true) to 242023.68 (if believed), `returning_customer_product_sales` from 78008.53 (true) to 122112.83 (if believed)
  Orders in this store that carry it (first 12): WS-5267, WS-5269, WS-5270, WS-5275, WS-5276, WS-5277, WS-5280, WS-5291, WS-5292, WS-5294, WS-5295, WS-5297

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

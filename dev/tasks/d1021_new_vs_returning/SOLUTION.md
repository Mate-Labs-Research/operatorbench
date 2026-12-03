# Solution note: d1021_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 392
- `returning_customers`: 327
- `new_customer_orders`: 417
- `new_customer_product_sales`: 38648.98
- `returning_customer_product_sales`: 26774.48

## What moves the answer

- **store_time** moves `new_customers` from 392 (true) to 399 (if believed), `returning_customers` from 327 (true) to 325 (if believed), `new_customer_orders` from 417 (true) to 426 (if believed), `new_customer_product_sales` from 38648.98 (true) to 39136.73 (if believed), `returning_customer_product_sales` from 26774.48 (true) to 26745.26 (if believed)
- **return_status** moves `new_customer_product_sales` from 38648.98 (true) to 38684.99 (if believed)
  Orders in this store that carry it (first 12): #7811, #8562, #11713, #13080, #15004, #16236, #17243, #19910, #20025, #20316, #22247, #23607
- **paid_status** moves `new_customers` from 392 (true) to 515 (if believed), `returning_customers` from 327 (true) to 385 (if believed), `new_customer_orders` from 417 (true) to 564 (if believed), `new_customer_product_sales` from 38648.98 (true) to 34802.41 (if believed), `returning_customer_product_sales` from 26774.48 (true) to 30621.05 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229
- **order_count** moves `new_customers` from 392 (true) to 360 (if believed), `returning_customers` from 327 (true) to 359 (if believed), `new_customer_orders` from 417 (true) to 382 (if believed), `new_customer_product_sales` from 38648.98 (true) to 34541.11 (if believed), `returning_customer_product_sales` from 26774.48 (true) to 30882.35 (if believed)
  Orders in this store that carry it (first 12): #6354, #6783, #8961, #9219, #10489, #11208, #11971, #12522, #13375, #14733, #15289, #15525

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

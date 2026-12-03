# Solution note: d1024_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 647
- `returning_customers`: 237
- `new_customer_orders`: 668
- `new_customer_product_sales`: 73140.88
- `returning_customer_product_sales`: 25899.43

## What moves the answer

- **store_time** moves `new_customers` from 647 (true) to 653 (if believed), `returning_customers` from 237 (true) to 236 (if believed), `new_customer_orders` from 668 (true) to 674 (if believed), `new_customer_product_sales` from 73140.88 (true) to 74416.16 (if believed), `returning_customer_product_sales` from 25899.43 (true) to 25609.93 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 73140.88 (true) to 73114.38 (if believed)
  Orders in this store that carry it (first 12): #4920, #5341, #6007, #6118, #6625, #6851, #6910, #7034, #7137, #7628, #8004, #8760
- **return_status** moves `new_customer_product_sales` from 73140.88 (true) to 73180.97 (if believed), `returning_customer_product_sales` from 25899.43 (true) to 25940.42 (if believed)
  Orders in this store that carry it (first 12): #4347, #4371, #4555, #4920, #4933, #5180, #5341, #5686, #6007, #6118, #6625, #6660
- **no_feed** moves `returning_customers` from 237 (true) to 236 (if believed), `new_customer_product_sales` from 73140.88 (true) to 73345.06 (if believed), `returning_customer_product_sales` from 25899.43 (true) to 25695.25 (if believed)
  Orders in this store that carry it (first 12): #4196, #4212, #4215, #4220, #4226, #4227, #4240, #4244, #4250, #4265, #4266, #4267
- **paid_status** moves `returning_customers` from 237 (true) to 250 (if believed), `new_customer_orders` from 668 (true) to 675 (if believed), `new_customer_product_sales` from 73140.88 (true) to 72855.63 (if believed), `returning_customer_product_sales` from 25899.43 (true) to 26184.68 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914
- **order_count** moves `new_customers` from 647 (true) to 610 (if believed), `returning_customers` from 237 (true) to 274 (if believed), `new_customer_orders` from 668 (true) to 631 (if believed), `new_customer_product_sales` from 73140.88 (true) to 68640.85 (if believed), `returning_customer_product_sales` from 25899.43 (true) to 30399.46 (if believed)
  Orders in this store that carry it (first 12): #4197, #4203, #4206, #4207, #4210, #4218, #4223, #4224, #4226, #4241, #4244, #4246

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1034_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1797
- `returning_customers`: 466
- `new_customer_orders`: 1961
- `new_customer_product_sales`: 286099.07
- `returning_customer_product_sales`: 77061.97

## What moves the answer

- **addon** moves `new_customer_product_sales` from 286099.07 (true) to 286132.21 (if believed)
  Orders in this store that carry it (first 12): #7383, #7523, #7845, #8121, #8430, #8805, #9649, #10182, #10197, #12796, #13215, #13300
- **store_time** moves `new_customers` from 1797 (true) to 1786 (if believed), `returning_customers` from 466 (true) to 465 (if believed), `new_customer_orders` from 1961 (true) to 1948 (if believed), `new_customer_product_sales` from 286099.07 (true) to 283205.95 (if believed), `returning_customer_product_sales` from 77061.97 (true) to 77212.3 (if believed)
- **test_flag** moves `new_customers` from 1797 (true) to 1798 (if believed), `new_customer_orders` from 1961 (true) to 1962 (if believed), `new_customer_product_sales` from 286099.07 (true) to 286099.08 (if believed)
  Orders in this store that carry it (first 12): #7921, #7924, #8191, #8363, #10533, #11895, #11971, #15178, #15601, #16336, #18044, #18239
- **kept_refund** moves `new_customer_product_sales` from 286099.07 (true) to 285986.12 (if believed)
  Orders in this store that carry it (first 10): #8399, #10598, #15126, #15573, #17981, #19905, #20237, #21764, #24498, #24901
- **return_status** moves `new_customer_product_sales` from 286099.07 (true) to 288841.9 (if believed), `returning_customer_product_sales` from 77061.97 (true) to 77353.73 (if believed)
  Orders in this store that carry it (first 12): #6877, #6882, #6966, #7015, #7087, #7111, #7130, #7315, #7525, #7569, #7652, #7964
- **order_count** moves `new_customers` from 1797 (true) to 1819 (if believed), `returning_customers` from 466 (true) to 444 (if believed), `new_customer_orders` from 1961 (true) to 1986 (if believed), `new_customer_product_sales` from 286099.07 (true) to 290745.77 (if believed), `returning_customer_product_sales` from 77061.97 (true) to 72415.27 (if believed)
  Orders in this store that carry it (first 12): #6827, #6828, #6834, #6836, #6882, #6901, #6903, #6945, #6974, #6981, #7036, #7039

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

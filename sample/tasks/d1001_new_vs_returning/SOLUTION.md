# Solution note: d1001_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2721
- `returning_customers`: 855
- `new_customer_orders`: 2807
- `new_customer_product_sales`: 446628.09
- `returning_customer_product_sales`: 136561.11

## What moves the answer

- **store_time** moves `new_customers` from 2721 (true) to 2750 (if believed), `returning_customers` from 855 (true) to 861 (if believed), `new_customer_orders` from 2807 (true) to 2838 (if believed), `new_customer_product_sales` from 446628.09 (true) to 451629.36 (if believed), `returning_customer_product_sales` from 136561.11 (true) to 138651.64 (if believed)
- **cancel_refund** moves `new_customers` from 2721 (true) to 2722 (if believed), `returning_customers` from 855 (true) to 857 (if believed), `new_customer_orders` from 2807 (true) to 2808 (if believed), `new_customer_product_sales` from 446628.09 (true) to 446473.09 (if believed), `returning_customer_product_sales` from 136561.11 (true) to 136716.11 (if believed)
  Orders in this store that carry it (first 12): #4884, #6024, #6303, #6826, #9857, #11011, #12377, #12384, #14462, #15548, #15899, #15940
- **return_status** moves `new_customer_product_sales` from 446628.09 (true) to 448021.03 (if believed), `returning_customer_product_sales` from 136561.11 (true) to 137324.61 (if believed)
  Orders in this store that carry it (first 12): #4177, #4256, #4289, #4436, #4540, #4625, #4804, #4832, #4903, #4925, #4940, #4961
- **paid_status** moves `returning_customers` from 855 (true) to 859 (if believed)
  Orders in this store that carry it (first 12): #5394, #5898, #6169, #6935, #7000, #7129, #8395, #8697, #8862, #8981, #9263, #9973
- **order_count** moves `new_customers` from 2721 (true) to 2538 (if believed), `returning_customers` from 855 (true) to 1038 (if believed), `new_customer_orders` from 2807 (true) to 2616 (if believed), `new_customer_product_sales` from 446628.09 (true) to 413134.09 (if believed), `returning_customer_product_sales` from 136561.11 (true) to 170055.11 (if believed)
  Orders in this store that carry it (first 12): #4127, #4142, #4151, #4154, #4191, #4193, #4198, #4199, #4200, #4205, #4207, #4217

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

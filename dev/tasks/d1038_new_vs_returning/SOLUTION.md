# Solution note: d1038_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 742
- `returning_customers`: 1002
- `new_customer_orders`: 800
- `new_customer_product_sales`: 40609.85
- `returning_customer_product_sales`: 57128.03

## What moves the answer

- **store_time** moves `new_customers` from 742 (true) to 744 (if believed), `returning_customers` from 1002 (true) to 996 (if believed), `new_customer_orders` from 800 (true) to 807 (if believed), `new_customer_product_sales` from 40609.85 (true) to 41004.49 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 56985.41 (if believed)
- **cancel_refund** moves `new_customers` from 742 (true) to 743 (if believed), `returning_customers` from 1002 (true) to 1007 (if believed), `new_customer_orders` from 800 (true) to 801 (if believed), `new_customer_product_sales` from 40609.85 (true) to 40572.95 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 57164.93 (if believed)
  Orders in this store that carry it (first 12): #9354-US, #9974-US, #10253-US, #10429-US, #12481-US, #12752-US, #12875-US, #13793-US, #14421-US, #14844-US, #15002-US, #15236-US
- **kept_refund** moves `new_customer_product_sales` from 40609.85 (true) to 40454.94 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 56640.52 (if believed)
  Orders in this store that carry it (first 12): #9788-US, #10032-US, #10313-US, #10334-US, #10984-US, #11143-US, #11647-US, #11901-US, #12016-US, #12194-US, #12772-US, #12918-US
- **return_status** moves `new_customer_product_sales` from 40609.85 (true) to 40454.94 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 56640.52 (if believed)
  Orders in this store that carry it (first 12): #9788-US, #10032-US, #10313-US, #10334-US, #10984-US, #11143-US, #11647-US, #11901-US, #12016-US, #12194-US, #12772-US, #12918-US
- **no_feed** moves `new_customers` from 742 (true) to 727 (if believed), `returning_customers` from 1002 (true) to 969 (if believed), `new_customer_orders` from 800 (true) to 784 (if believed), `new_customer_product_sales` from 40609.85 (true) to 41186.4 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 56460.58 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `new_customers` from 742 (true) to 1047 (if believed), `returning_customers` from 1002 (true) to 1112 (if believed), `new_customer_orders` from 800 (true) to 1157 (if believed), `new_customer_product_sales` from 40609.85 (true) to 38404.38 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 59333.5 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US
- **order_count** moves `new_customers` from 742 (true) to 666 (if believed), `returning_customers` from 1002 (true) to 1078 (if believed), `new_customer_orders` from 800 (true) to 720 (if believed), `new_customer_product_sales` from 40609.85 (true) to 36986.11 (if believed), `returning_customer_product_sales` from 57128.03 (true) to 60751.77 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

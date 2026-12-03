# Solution note: d1013_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 658
- `returning_customers`: 216
- `new_customer_orders`: 670
- `new_customer_product_sales`: 115065.86
- `returning_customer_product_sales`: 39655.51

## What moves the answer

- **store_time** moves `new_customers` from 658 (true) to 660 (if believed), `returning_customers` from 216 (true) to 214 (if believed), `new_customer_orders` from 670 (true) to 672 (if believed), `new_customer_product_sales` from 115065.86 (true) to 115159.65 (if believed), `returning_customer_product_sales` from 39655.51 (true) to 38766.51 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 115065.86 (true) to 115010.06 (if believed)
  Orders in this store that carry it (first 12): #3680, #3685, #3955, #4116, #4120, #4288, #4443, #4465, #4486, #4694, #4814, #4849
- **return_status** moves `new_customer_product_sales` from 115065.86 (true) to 115010.06 (if believed), `returning_customer_product_sales` from 39655.51 (true) to 39856.96 (if believed)
  Orders in this store that carry it (first 12): #3680, #3685, #3955, #4116, #4120, #4165, #4280, #4288, #4443, #4465, #4486, #4604
- **paid_status** moves `returning_customers` from 216 (true) to 217 (if believed), `new_customer_orders` from 670 (true) to 672 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502
- **order_count** moves `new_customers` from 658 (true) to 791 (if believed), `returning_customers` from 216 (true) to 83 (if believed), `new_customer_orders` from 670 (true) to 807 (if believed), `new_customer_product_sales` from 115065.86 (true) to 140084.22 (if believed), `returning_customer_product_sales` from 39655.51 (true) to 14637.15 (if believed)
  Orders in this store that carry it (first 12): #3659, #3661, #3664, #3666, #3667, #3668, #3669, #3671, #3673, #3674, #3676, #3677

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

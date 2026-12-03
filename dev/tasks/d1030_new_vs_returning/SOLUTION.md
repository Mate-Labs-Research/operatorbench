# Solution note: d1030_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 3492
- `returning_customers`: 1085
- `new_customer_orders`: 3653
- `new_customer_product_sales`: 1647342.77
- `returning_customer_product_sales`: 501659.29

## What moves the answer

- **store_time** moves `new_customers` from 3492 (true) to 3444 (if believed), `returning_customers` from 1085 (true) to 1070 (if believed), `new_customer_orders` from 3653 (true) to 3600 (if believed), `new_customer_product_sales` from 1647342.77 (true) to 1622040.2 (if believed), `returning_customer_product_sales` from 501659.29 (true) to 499113.86 (if believed)
- **cancel_refund** moves `new_customers` from 3492 (true) to 3493 (if believed), `new_customer_orders` from 3653 (true) to 3654 (if believed)
  Orders in this store that carry it (first 12): #4523, #4845, #5607, #5874, #8918, #9404, #10316, #11103, #12142, #12367, #14648, #21879
- **no_feed** moves `new_customers` from 3492 (true) to 3495 (if believed), `returning_customers` from 1085 (true) to 1075 (if believed), `new_customer_orders` from 3653 (true) to 3655 (if believed), `new_customer_product_sales` from 1647342.77 (true) to 1650879.79 (if believed), `returning_customer_product_sales` from 501659.29 (true) to 497300.82 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `new_customers` from 3492 (true) to 3627 (if believed), `returning_customers` from 1085 (true) to 1249 (if believed), `new_customer_orders` from 3653 (true) to 3817 (if believed), `new_customer_product_sales` from 1647342.77 (true) to 1627346.85 (if believed), `returning_customer_product_sales` from 501659.29 (true) to 521655.21 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739
- **order_count** moves `new_customers` from 3492 (true) to 3509 (if believed), `returning_customers` from 1085 (true) to 1068 (if believed), `new_customer_orders` from 3653 (true) to 3672 (if believed), `new_customer_product_sales` from 1647342.77 (true) to 1651996.09 (if believed), `returning_customer_product_sales` from 501659.29 (true) to 497005.97 (if believed)
  Orders in this store that carry it (first 12): #4441, #4458, #4472, #4496, #4505, #4517, #4525, #4530, #4552, #4581, #4588, #4590

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

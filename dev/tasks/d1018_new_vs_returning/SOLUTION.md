# Solution note: d1018_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 627
- `returning_customers`: 171
- `new_customer_orders`: 694
- `new_customer_product_sales`: 220615.92
- `returning_customer_product_sales`: 51673.43

## What moves the answer

- **store_time** moves `new_customers` from 627 (true) to 623 (if believed), `new_customer_orders` from 694 (true) to 691 (if believed), `new_customer_product_sales` from 220615.92 (true) to 219750.53 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 51621.82 (if believed)
- **cancel_refund** moves `new_customer_orders` from 694 (true) to 695 (if believed)
  Orders in this store that carry it (first 8): #5079, #5957, #6786, #7407, #8932, #9711, #11936, #12141
- **kept_refund** moves `new_customer_product_sales` from 220615.92 (true) to 220390.57 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 51527.78 (if believed)
  Orders in this store that carry it (first 12): #4285, #4409, #4498, #4502, #4603, #4762, #4776, #5021, #5212, #5580, #5590, #5785
- **return_status** moves `new_customer_product_sales` from 220615.92 (true) to 220418.82 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 51527.78 (if believed)
  Orders in this store that carry it (first 12): #4285, #4338, #4409, #4498, #4502, #4603, #4727, #4762, #4776, #5021, #5212, #5580
- **no_feed** moves `new_customers` from 627 (true) to 615 (if believed), `returning_customers` from 171 (true) to 163 (if believed), `new_customer_orders` from 694 (true) to 675 (if believed), `new_customer_product_sales` from 220615.92 (true) to 221428.09 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 50625.75 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `new_customers` from 627 (true) to 642 (if believed), `returning_customers` from 171 (true) to 179 (if believed), `new_customer_orders` from 694 (true) to 709 (if believed), `new_customer_product_sales` from 220615.92 (true) to 220241.32 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 52048.03 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782
- **order_count** moves `new_customers` from 627 (true) to 507 (if believed), `returning_customers` from 171 (true) to 291 (if believed), `new_customer_orders` from 694 (true) to 568 (if believed), `new_customer_product_sales` from 220615.92 (true) to 184988.73 (if believed), `returning_customer_product_sales` from 51673.43 (true) to 87300.62 (if believed)
  Orders in this store that carry it (first 12): #4110, #4113, #4124, #4130, #4133, #4140, #4141, #4148, #4157, #4161, #4165, #4167

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

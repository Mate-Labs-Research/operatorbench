# Solution note: d1023_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1961
- `returning_customers`: 548
- `new_customer_orders`: 2080
- `new_customer_product_sales`: 185855.87
- `returning_customer_product_sales`: 43980.71

## What moves the answer

- **imported** moves `new_customers` from 1961 (true) to 1960 (if believed), `new_customer_orders` from 2080 (true) to 2079 (if believed), `new_customer_product_sales` from 185855.87 (true) to 185626.39 (if believed)
  Orders in this store that carry it (first 12): #5695, #5696, #5697, #5698, #5699, #5700, #5701, #5702, #5703, #5704, #5705, #5706
- **store_time** moves `new_customers` from 1961 (true) to 1954 (if believed), `returning_customers` from 548 (true) to 547 (if believed), `new_customer_orders` from 2080 (true) to 2072 (if believed), `new_customer_product_sales` from 185855.87 (true) to 185543.78 (if believed), `returning_customer_product_sales` from 43980.71 (true) to 43738.73 (if believed)
- **cancel_refund** moves `new_customers` from 1961 (true) to 1963 (if believed), `returning_customers` from 548 (true) to 549 (if believed), `new_customer_orders` from 2080 (true) to 2082 (if believed)
  Orders in this store that carry it (first 8): #9361, #10670, #12516, #12569, #14828, #18291, #19205, #19987
- **kept_refund** moves `new_customer_product_sales` from 185855.87 (true) to 185662.41 (if believed), `returning_customer_product_sales` from 43980.71 (true) to 43841.33 (if believed)
  Orders in this store that carry it (first 12): #8172, #9613, #9832, #9977, #10461, #10653, #10932, #11049, #11052, #11065, #12239, #12641
- **return_status** moves `new_customer_product_sales` from 185855.87 (true) to 185675.9 (if believed), `returning_customer_product_sales` from 43980.71 (true) to 43860.32 (if believed)
  Orders in this store that carry it (first 12): #8172, #8227, #9025, #9613, #9832, #9977, #10461, #10518, #10653, #10932, #11049, #11052
- **paid_status** moves `returning_customers` from 548 (true) to 549 (if believed), `new_customer_orders` from 2080 (true) to 2082 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683
- **order_count** moves `new_customers` from 1961 (true) to 1579 (if believed), `returning_customers` from 548 (true) to 930 (if believed), `new_customer_orders` from 2080 (true) to 1673 (if believed), `new_customer_product_sales` from 185855.87 (true) to 148960.81 (if believed), `returning_customer_product_sales` from 43980.71 (true) to 80875.77 (if believed)
  Orders in this store that carry it (first 12): #5694, #5696, #5700, #5704, #5716, #5721, #5724, #5726, #5729, #5730, #5735, #5736

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

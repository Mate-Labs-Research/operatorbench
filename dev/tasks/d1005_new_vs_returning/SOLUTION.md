# Solution note: d1005_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 1686
- `returning_customers`: 788
- `new_customer_orders`: 1792
- `new_customer_product_sales`: 235347.85
- `returning_customer_product_sales`: 101106.22

## What moves the answer

- **addon** moves `new_customer_product_sales` from 235347.85 (true) to 235726.05 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 101242.77 (if believed)
  Orders in this store that carry it (first 12): #5384, #5904, #5987, #6022, #6412, #7101, #7609, #7852, #7909, #8389, #8955, #9470
- **store_time** moves `new_customers` from 1686 (true) to 1688 (if believed), `returning_customers` from 788 (true) to 793 (if believed), `new_customer_orders` from 1792 (true) to 1795 (if believed), `new_customer_product_sales` from 235347.85 (true) to 235484.62 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 101382.07 (if believed)
- **cancel_refund** moves `new_customers` from 1686 (true) to 1688 (if believed), `new_customer_orders` from 1792 (true) to 1794 (if believed)
  Orders in this store that carry it (first 12): #4678, #5396, #6225, #6609, #6775, #7009, #7679, #8418, #8587, #8672, #8691, #8753
- **kept_refund** moves `new_customer_product_sales` from 235347.85 (true) to 234476.71 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 100694.72 (if believed)
  Orders in this store that carry it (first 12): #4821, #4882, #5012, #5024, #5240, #5473, #6251, #6256, #6335, #6340, #6375, #6765
- **return_status** moves `new_customer_product_sales` from 235347.85 (true) to 249284.59 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 106120.39 (if believed)
  Orders in this store that carry it (first 12): #4475, #4482, #4491, #4514, #4517, #4526, #4547, #4556, #4557, #4567, #4574, #4598
- **no_feed** moves `returning_customers` from 788 (true) to 779 (if believed), `new_customer_orders` from 1792 (true) to 1794 (if believed), `new_customer_product_sales` from 235347.85 (true) to 236128.48 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 100270.59 (if believed)
  Orders in this store that carry it (first 12): #4480, #4488, #4490, #4497, #4501, #4507, #4511, #4521, #4527, #4534, #4537, #4544
- **paid_status** moves `new_customers` from 1686 (true) to 1717 (if believed), `returning_customers` from 788 (true) to 825 (if believed), `new_customer_orders` from 1792 (true) to 1829 (if believed), `new_customer_product_sales` from 235347.85 (true) to 233112.75 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 103341.32 (if believed)
  Orders in this store that carry it (first 12): #4481, #4513, #4542, #4549, #4565, #4569, #4578, #4613, #4621, #4622, #4624, #4694
- **order_count** moves `new_customers` from 1686 (true) to 1687 (if believed), `returning_customers` from 788 (true) to 787 (if believed), `new_customer_orders` from 1792 (true) to 1794 (if believed), `new_customer_product_sales` from 235347.85 (true) to 235176.46 (if believed), `returning_customer_product_sales` from 101106.22 (true) to 101277.61 (if believed)
  Orders in this store that carry it (first 12): #4471, #4488, #4498, #4507, #4509, #4585, #4634, #4658, #4689, #4696, #4725, #4751

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

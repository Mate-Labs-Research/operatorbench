# Solution note: d1004_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2008
- `returning_customers`: 764
- `new_customer_orders`: 2128
- `new_customer_product_sales`: 73810.8
- `returning_customer_product_sales`: 27710.55

## What moves the answer

- **store_time** moves `new_customers` from 2008 (true) to 2012 (if believed), `returning_customers` from 764 (true) to 766 (if believed), `new_customer_product_sales` from 73810.8 (true) to 73767.51 (if believed), `returning_customer_product_sales` from 27710.55 (true) to 27919.35 (if believed)
- **cancel_refund** moves `new_customers` from 2008 (true) to 2013 (if believed), `returning_customers` from 764 (true) to 765 (if believed), `new_customer_orders` from 2128 (true) to 2133 (if believed)
  Orders in this store that carry it (first 12): #4949, #4959, #4987, #5009, #5634, #6240, #6369, #6414, #6725, #7438, #7671, #7753
- **kept_refund** moves `new_customer_product_sales` from 73810.8 (true) to 73735.85 (if believed)
  Orders in this store that carry it (first 12): #7712, #7814, #8197, #8240, #9479, #9703, #9840, #12006, #14125, #14590, #15783, #16160
- **return_status** moves `new_customer_product_sales` from 73810.8 (true) to 74304.57 (if believed), `returning_customer_product_sales` from 27710.55 (true) to 27927.19 (if believed)
  Orders in this store that carry it (first 12): #4414, #4569, #4792, #4793, #4810, #4909, #4925, #5051, #5117, #5154, #5219, #5229
- **no_feed** moves `new_customers` from 2008 (true) to 2007 (if believed), `returning_customers` from 764 (true) to 761 (if believed), `new_customer_orders` from 2128 (true) to 2126 (if believed), `new_customer_product_sales` from 73810.8 (true) to 73857.1 (if believed), `returning_customer_product_sales` from 27710.55 (true) to 27664.25 (if believed)
  Orders in this store that carry it (first 12): #4400, #4404, #4405, #4411, #4413, #4416, #4417, #4418, #4419, #4422, #4423, #4424
- **paid_status** moves `new_customers` from 2008 (true) to 2018 (if believed), `returning_customers` from 764 (true) to 775 (if believed), `new_customer_orders` from 2128 (true) to 2141 (if believed), `new_customer_product_sales` from 73810.8 (true) to 73526.7 (if believed), `returning_customer_product_sales` from 27710.55 (true) to 27994.65 (if believed)
  Orders in this store that carry it (first 12): #4422, #4469, #4542, #4668, #4808, #4821, #4822, #4883, #4934, #5037, #5073, #5084
- **order_count** moves `new_customers` from 2008 (true) to 2012 (if believed), `returning_customers` from 764 (true) to 760 (if believed), `new_customer_orders` from 2128 (true) to 2134 (if believed), `new_customer_product_sales` from 73810.8 (true) to 74096.66 (if believed), `returning_customer_product_sales` from 27710.55 (true) to 27424.69 (if believed)
  Orders in this store that carry it (first 12): #4430, #4442, #4446, #4505, #4520, #4539, #4563, #4566, #4714, #4781, #4795, #4801

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

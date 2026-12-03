# Solution note: d1041_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2809
- `returning_customers`: 2635
- `new_customer_orders`: 2924
- `new_customer_product_sales`: 159047.45
- `returning_customer_product_sales`: 177791.75 (also accepted: [177860.55])

## What moves the answer

- **addon** moves `new_customer_product_sales` from 159047.45 (true) to 159427.46 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 177860.55 (if believed)
  Orders in this store that carry it (first 12): STU4234, STU4436, STU4627, STU5079, STU5385, STU5681, STU5961, STU8421, STU8911, STU9214, STU9501, STU9771
- **store_time** moves `new_customers` from 2809 (true) to 2773 (if believed), `returning_customers` from 2635 (true) to 2620 (if believed), `new_customer_orders` from 2924 (true) to 2890 (if believed), `new_customer_product_sales` from 159047.45 (true) to 157125.61 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 176848.59 (if believed)
- **kept_refund** moves `new_customer_product_sales` from 159047.45 (true) to 158997.05 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 177711.56 (if believed)
  Orders in this store that carry it (first 12): STU4109, STU4116, STU4567, STU4782, STU5102, STU5359, STU5908, STU6747, STU6957, STU8705, STU9467, STU10060
- **return_status** moves `new_customer_product_sales` from 159047.45 (true) to 159769.27 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 178334.01 (if believed)
  Orders in this store that carry it (first 12): STU3781, STU3952, STU4038, STU4055, STU4136, STU4218, STU4224, STU4337, STU4459, STU4466, STU4485, STU4561
- **no_feed** moves `new_customers` from 2809 (true) to 2810 (if believed), `returning_customers` from 2635 (true) to 2630 (if believed), `new_customer_orders` from 2924 (true) to 2925 (if believed), `new_customer_product_sales` from 159047.45 (true) to 159247.9 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 177591.3 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3744, STU3745, STU3747, STU3754, STU3755, STU3779, STU3800, STU3808, STU3817, STU3823, STU3825
- **paid_status** moves `new_customers` from 2809 (true) to 2845 (if believed), `returning_customers` from 2635 (true) to 2650 (if believed), `new_customer_orders` from 2924 (true) to 2966 (if believed), `new_customer_product_sales` from 159047.45 (true) to 158914.73 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 177924.47 (if believed)
  Orders in this store that carry it (first 12): STU3913, STU3918, STU4015, STU4127, STU4334, STU4336, STU4499, STU4523, STU4978, STU5167, STU5316, STU5441
- **order_count** moves `new_customers` from 2809 (true) to 2921 (if believed), `returning_customers` from 2635 (true) to 2523 (if believed), `new_customer_orders` from 2924 (true) to 3048 (if believed), `new_customer_product_sales` from 159047.45 (true) to 165644.24 (if believed), `returning_customer_product_sales` from 177791.75 (true) to 171194.96 (if believed)
  Orders in this store that carry it (first 12): STU3741, STU3745, STU3749, STU3759, STU3764, STU3769, STU3777, STU3779, STU3785, STU3799, STU3800, STU3831

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1028_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 720
- `returning_customers`: 2250
- `new_customer_orders`: 756
- `new_customer_product_sales`: 119612.37
- `returning_customer_product_sales`: 309023.17

## What moves the answer

- **store_time** moves `new_customers` from 720 (true) to 724 (if believed), `returning_customers` from 2250 (true) to 2246 (if believed), `new_customer_orders` from 756 (true) to 766 (if believed), `new_customer_product_sales` from 119612.37 (true) to 121149.51 (if believed), `returning_customer_product_sales` from 309023.17 (true) to 308721.75 (if believed)
- **cancel_refund** moves `new_customers` from 720 (true) to 721 (if believed), `returning_customers` from 2250 (true) to 2255 (if believed), `new_customer_orders` from 756 (true) to 757 (if believed), `new_customer_product_sales` from 119612.37 (true) to 119370.37 (if believed), `returning_customer_product_sales` from 309023.17 (true) to 309265.17 (if believed)
  Orders in this store that carry it (first 12): #PW3581, #PW3786, #PW4514, #PW4988, #PW5121, #PW5157, #PW6527, #PW6640, #PW7408, #PW7587, #PW8023, #PW8774
- **kept_refund** moves `new_customer_product_sales` from 119612.37 (true) to 119432.93 (if believed), `returning_customer_product_sales` from 309023.17 (true) to 308852.17 (if believed)
  Orders in this store that carry it (first 12): #PW4533, #PW4861, #PW6069, #PW7611, #PW7837, #PW8101, #PW9545, #PW10417, #PW11473, #PW11774, #PW11811, #PW12373
- **return_status** moves `new_customer_product_sales` from 119612.37 (true) to 120280.43 (if believed), `returning_customer_product_sales` from 309023.17 (true) to 315674.88 (if believed)
  Orders in this store that carry it (first 12): #PW3322, #PW3414, #PW3440, #PW3486, #PW3522, #PW3524, #PW3623, #PW3633, #PW3659, #PW3697, #PW3699, #PW3722
- **no_feed** moves `returning_customers` from 2250 (true) to 2249 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596
- **paid_status** moves `new_customers` from 720 (true) to 722 (if believed), `new_customer_orders` from 756 (true) to 758 (if believed)
  Orders in this store that carry it (first 12): #PW3331, #PW3549, #PW4151, #PW4229, #PW5802, #PW6001, #PW6366, #PW7482, #PW7522, #PW8872, #PW9445, #PW9864
- **order_count** moves `new_customers` from 720 (true) to 708 (if believed), `returning_customers` from 2250 (true) to 2262 (if believed), `new_customer_orders` from 756 (true) to 744 (if believed), `new_customer_product_sales` from 119612.37 (true) to 117826.13 (if believed), `returning_customer_product_sales` from 309023.17 (true) to 310809.41 (if believed)
  Orders in this store that carry it (first 12): #PW3366, #PW3419, #PW3997, #PW4168, #PW4209, #PW4412, #PW4436, #PW4639, #PW4646, #PW4675, #PW4733, #PW4781

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

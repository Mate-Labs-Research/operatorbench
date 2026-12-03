# Solution note: d1003_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 2727
- `returning_customers`: 849
- `new_customer_orders`: 2820
- `new_customer_product_sales`: 259873.74
- `returning_customer_product_sales`: 81478.71

## What moves the answer

- **store_time** moves `new_customers` from 2727 (true) to 2706 (if believed), `returning_customers` from 849 (true) to 837 (if believed), `new_customer_orders` from 2820 (true) to 2794 (if believed), `new_customer_product_sales` from 259873.74 (true) to 256382.8 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 80439.23 (if believed)
- **cancel_refund** moves `new_customers` from 2727 (true) to 2728 (if believed), `new_customer_orders` from 2820 (true) to 2821 (if believed)
  Orders in this store that carry it (first 4): #NW13917, #NW17112, #NW25166, #NW28993
- **kept_refund** moves `new_customer_product_sales` from 259873.74 (true) to 259819.84 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 81374.73 (if believed)
  Orders in this store that carry it (first 12): #NW8970, #NW9073, #NW9121, #NW9542, #NW9641, #NW9678, #NW10085, #NW10127, #NW10331, #NW10389, #NW10994, #NW11183
- **return_status** moves `new_customer_product_sales` from 259873.74 (true) to 259819.84 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 81374.73 (if believed)
  Orders in this store that carry it (first 12): #NW8970, #NW9073, #NW9121, #NW9542, #NW9641, #NW9678, #NW10085, #NW10127, #NW10331, #NW10389, #NW10994, #NW11183
- **no_feed** moves `new_customers` from 2727 (true) to 2726 (if believed), `returning_customers` from 849 (true) to 848 (if believed), `new_customer_orders` from 2820 (true) to 2819 (if believed), `new_customer_product_sales` from 259873.74 (true) to 259926.74 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 81425.71 (if believed)
  Orders in this store that carry it (first 12): #NW8885, #NW9050, #NW9106, #NW9185, #NW9327, #NW9712, #NW9818, #NW9946, #NW10030, #NW10107, #NW10794, #NW10859
- **paid_status** moves `new_customers` from 2727 (true) to 2940 (if believed), `returning_customers` from 849 (true) to 981 (if believed), `new_customer_orders` from 2820 (true) to 3062 (if believed), `new_customer_product_sales` from 259873.74 (true) to 255803.63 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 85548.82 (if believed)
  Orders in this store that carry it (first 12): #NW8996, #NW9004, #NW9024, #NW9087, #NW9100, #NW9123, #NW9247, #NW9322, #NW9336, #NW9355, #NW9421, #NW9422
- **order_count** moves `new_customers` from 2727 (true) to 2719 (if believed), `returning_customers` from 849 (true) to 857 (if believed), `new_customer_orders` from 2820 (true) to 2816 (if believed), `new_customer_product_sales` from 259873.74 (true) to 259158.01 (if believed), `returning_customer_product_sales` from 81478.71 (true) to 82194.44 (if believed)
  Orders in this store that carry it (first 12): #NW9025, #NW9066, #NW9088, #NW9094, #NW9100, #NW9104, #NW9138, #NW9143, #NW9170, #NW9209, #NW9230, #NW9241

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

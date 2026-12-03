# Solution note: d1033_new_vs_returning

Family: new_vs_returning (customers). Draw: natural.

## Answer

- `new_customers`: 2075
- `returning_customers`: 697
- `new_customer_orders`: 2153
- `new_customer_product_sales`: 226235.66
- `returning_customer_product_sales`: 94495.64

## What moves the answer

- **store_time** moves `new_customers` from 2075 (true) to 2069 (if believed), `returning_customers` from 697 (true) to 700 (if believed), `new_customer_orders` from 2153 (true) to 2148 (if believed), `new_customer_product_sales` from 226235.66 (true) to 224886.99 (if believed), `returning_customer_product_sales` from 94495.64 (true) to 94826.83 (if believed)
- **test_flag** moves `returning_customers` from 697 (true) to 698 (if believed), `returning_customer_product_sales` from 94495.64 (true) to 94495.65 (if believed)
  Orders in this store that carry it (first 12): #SC5554, #SC5610, #SC5648, #SC6109, #SC7232, #SC8247, #SC8379, #SC9284, #SC9601, #SC10599, #SC10605, #SC11303
- **kept_refund** moves `new_customer_product_sales` from 226235.66 (true) to 225895.54 (if believed), `returning_customer_product_sales` from 94495.64 (true) to 94183.37 (if believed)
  Orders in this store that carry it (first 12): #SC5029, #SC5365, #SC6214, #SC6270, #SC6316, #SC6360, #SC6983, #SC7195, #SC7238, #SC7650, #SC8090, #SC8183
- **return_status** moves `new_customer_product_sales` from 226235.66 (true) to 226319.67 (if believed), `returning_customer_product_sales` from 94495.64 (true) to 94460.86 (if believed)
  Orders in this store that carry it (first 12): #SC5029, #SC5077, #SC5140, #SC5365, #SC6084, #SC6103, #SC6176, #SC6214, #SC6270, #SC6316, #SC6839, #SC6983
- **no_feed** moves `new_customers` from 2075 (true) to 2073 (if believed), `new_customer_orders` from 2153 (true) to 2151 (if believed)
  Orders in this store that carry it (first 12): #SC4971, #SC5192, #SC5226, #SC5279, #SC5320, #SC5521, #SC5628, #SC5644, #SC5664, #SC5742, #SC5799, #SC5846
- **paid_status** moves `new_customers` from 2075 (true) to 2076 (if believed), `returning_customers` from 697 (true) to 715 (if believed), `new_customer_orders` from 2153 (true) to 2161 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878
- **order_count** moves `new_customers` from 2075 (true) to 2113 (if believed), `returning_customers` from 697 (true) to 659 (if believed), `new_customer_orders` from 2153 (true) to 2191 (if believed), `new_customer_product_sales` from 226235.66 (true) to 230522.6 (if believed), `returning_customer_product_sales` from 94495.64 (true) to 90208.7 (if believed)
  Orders in this store that carry it (first 12): #SC4931, #SC4939, #SC4950, #SC4955, #SC4980, #SC5002, #SC5048, #SC5059, #SC5069, #SC5080, #SC5095, #SC5101

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

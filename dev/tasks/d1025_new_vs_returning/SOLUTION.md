# Solution note: d1025_new_vs_returning

Family: new_vs_returning (customers). Draw: adversarial.

## Answer

- `new_customers`: 2366
- `returning_customers`: 787
- `new_customer_orders`: 2467
- `new_customer_product_sales`: 143182.88
- `returning_customer_product_sales`: 46440.48

## What moves the answer

- **addon** moves `new_customer_product_sales` from 143182.88 (true) to 143268.88 (if believed)
  Orders in this store that carry it (first 11): #11722, #15941, #16038, #20166, #21322, #24135, #25585, #26463, #27213, #27723, #29606
- **store_time** moves `new_customers` from 2366 (true) to 2364 (if believed), `returning_customers` from 787 (true) to 788 (if believed), `new_customer_orders` from 2467 (true) to 2465 (if believed), `new_customer_product_sales` from 143182.88 (true) to 143865.85 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46672.37 (if believed)
- **cancel_refund** moves `new_customers` from 2366 (true) to 2369 (if believed), `returning_customers` from 787 (true) to 791 (if believed), `new_customer_orders` from 2467 (true) to 2470 (if believed), `new_customer_product_sales` from 143182.88 (true) to 143051.47 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46571.89 (if believed)
  Orders in this store that carry it (first 12): #8339, #8809, #8896, #9137, #9589, #10011, #10229, #10378, #11213, #11374, #11602, #12088
- **kept_refund** moves `new_customer_product_sales` from 143182.88 (true) to 143087.48 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46408.48 (if believed)
  Orders in this store that carry it (first 12): #8402, #10848, #13385, #14438, #16427, #19337, #20287, #20628, #20928, #21298, #25070, #25239
- **return_status** moves `new_customer_product_sales` from 143182.88 (true) to 143276.73 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46435.89 (if believed)
  Orders in this store that carry it (first 12): #8228, #8672, #10848, #12404, #13385, #14062, #14438, #14596, #16427, #16529, #18153, #18935
- **no_feed** moves `new_customers` from 2366 (true) to 2348 (if believed), `returning_customers` from 787 (true) to 780 (if believed), `new_customer_orders` from 2467 (true) to 2445 (if believed), `new_customer_product_sales` from 143182.88 (true) to 143130.23 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46408.48 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089
- **paid_status** moves `new_customers` from 2366 (true) to 2376 (if believed), `returning_customers` from 787 (true) to 796 (if believed), `new_customer_orders` from 2467 (true) to 2478 (if believed), `new_customer_product_sales` from 143182.88 (true) to 143157.88 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 46465.48 (if believed)
  Orders in this store that carry it (first 12): #9126, #9683, #9875, #9877, #9941, #10239, #11260, #11386, #11391, #11693, #12196, #12872
- **order_count** moves `new_customers` from 2366 (true) to 2382 (if believed), `returning_customers` from 787 (true) to 771 (if believed), `new_customer_orders` from 2467 (true) to 2482 (if believed), `new_customer_product_sales` from 143182.88 (true) to 144060.72 (if believed), `returning_customer_product_sales` from 46440.48 (true) to 45562.64 (if believed)
  Orders in this store that carry it (first 12): #8074, #8088, #8090, #8109, #8140, #8156, #8164, #8169, #8214, #8245, #8247, #8282

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

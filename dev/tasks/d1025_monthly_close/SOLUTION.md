# Solution note: d1025_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3458
- `gross_sales`: 266467.5
- `discounts`: 54503.22
- `returns`: 2230.47
- `net_sales`: 209733.81
- `shipping`: 21674.56
- `gift_card_sales`: 2975.0

## What moves the answer

- **addon** moves `gross_sales` from 266467.5 (true) to 266665.5 (if believed), `discounts` from 54503.22 (true) to 54530.37 (if believed), `net_sales` from 209733.81 (true) to 209904.66 (if believed)
  Orders in this store that carry it (first 11): #11722, #15941, #16038, #20166, #21322, #24135, #25585, #26463, #27213, #27723, #29606
- **store_time** moves `orders` from 3458 (true) to 3462 (if believed), `gross_sales` from 266467.5 (true) to 266310.5 (if believed), `discounts` from 54503.22 (true) to 54542.63 (if believed), `returns` from 2230.47 (true) to 2217.32 (if believed), `net_sales` from 209733.81 (true) to 209550.55 (if believed), `shipping` from 21674.56 (true) to 21665.03 (if believed), `gift_card_sales` from 2975.0 (true) to 3025.0 (if believed)
- **cancel_refund** moves `orders` from 3458 (true) to 3464 (if believed), `gross_sales` from 266467.5 (true) to 266834.5 (if believed), `discounts` from 54503.22 (true) to 54561.52 (if believed), `returns` from 2230.47 (true) to 2539.17 (if believed), `shipping` from 21674.56 (true) to 21709.81 (if believed)
  Orders in this store that carry it (first 12): #8339, #8809, #8896, #9137, #9589, #10011, #10229, #10378, #11213, #11374, #11602, #12088
- **kept_refund** moves `returns` from 2230.47 (true) to 2347.57 (if believed), `net_sales` from 209733.81 (true) to 209616.71 (if believed)
  Orders in this store that carry it (first 12): #8402, #10848, #13385, #14438, #16427, #19337, #20287, #20628, #20928, #21298, #25070, #25239
- **return_status** moves `returns` from 2230.47 (true) to 2155.67 (if believed), `net_sales` from 209733.81 (true) to 209808.61 (if believed)
  Orders in this store that carry it (first 12): #8228, #8672, #10848, #12404, #13385, #14062, #14438, #14596, #16427, #16529, #18153, #18935
- **no_feed** moves `orders` from 3458 (true) to 3434 (if believed), `gross_sales` from 266467.5 (true) to 264997.5 (if believed), `discounts` from 54503.22 (true) to 54206.49 (if believed), `returns` from 2230.47 (true) to 1308.13 (if believed), `net_sales` from 209733.81 (true) to 209482.88 (if believed), `shipping` from 21674.56 (true) to 21528.08 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089
- **paid_status** moves `orders` from 3458 (true) to 3475 (if believed), `gross_sales` from 266467.5 (true) to 267749.5 (if believed), `discounts` from 54503.22 (true) to 55785.22 (if believed)
  Orders in this store that carry it (first 12): #9126, #9683, #9875, #9877, #9941, #10239, #11260, #11386, #11391, #11693, #12196, #12872
- **shipping_basis** moves `shipping` from 21674.56 (true) to 21679.86 (if believed)
  Orders in this store that carry it (first 12): #8557, #8788, #11974, #13693, #14673, #15263, #15511, #15752, #17075, #17574, #17589, #18669

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

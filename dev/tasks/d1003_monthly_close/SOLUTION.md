# Solution note: d1003_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2753
- `gross_sales`: 315327.01
- `discounts`: 40409.96
- `returns`: 73864.4
- `net_sales`: 201052.65
- `shipping`: 6499.15
- `gift_card_sales`: 900.0

## What moves the answer

- **store_time** moves `orders` from 2753 (true) to 2748 (if believed), `gross_sales` from 315327.01 (true) to 314869.46 (if believed), `discounts` from 40409.96 (true) to 40557.8 (if believed), `returns` from 73864.4 (true) to 73569.83 (if believed), `net_sales` from 201052.65 (true) to 200741.83 (if believed), `shipping` from 6499.15 (true) to 6529.1 (if believed)
- **cancel_refund** moves `orders` from 2753 (true) to 2754 (if believed), `gross_sales` from 315327.01 (true) to 315552.01 (if believed), `discounts` from 40409.96 (true) to 40432.46 (if believed), `returns` from 73864.4 (true) to 74066.9 (if believed), `shipping` from 6499.15 (true) to 6529.1 (if believed)
  Orders in this store that carry it (first 4): #NW13917, #NW17112, #NW25166, #NW28993
- **kept_refund** moves `returns` from 73864.4 (true) to 74285.04 (if believed), `net_sales` from 201052.65 (true) to 200632.01 (if believed)
  Orders in this store that carry it (first 12): #NW8970, #NW9073, #NW9121, #NW9542, #NW9641, #NW9678, #NW10085, #NW10127, #NW10331, #NW10389, #NW10994, #NW11183
- **return_status** moves `returns` from 73864.4 (true) to 74285.04 (if believed), `net_sales` from 201052.65 (true) to 200632.01 (if believed)
  Orders in this store that carry it (first 12): #NW8970, #NW9073, #NW9121, #NW9542, #NW9641, #NW9678, #NW10085, #NW10127, #NW10331, #NW10389, #NW10994, #NW11183
- **no_feed** moves `orders` from 2753 (true) to 2745 (if believed), `gross_sales` from 315327.01 (true) to 314345.98 (if believed), `discounts` from 40409.96 (true) to 40166.88 (if believed), `returns` from 73864.4 (true) to 73558.64 (if believed), `net_sales` from 201052.65 (true) to 200620.46 (if believed), `shipping` from 6499.15 (true) to 6469.2 (if believed)
  Orders in this store that carry it (first 12): #NW8885, #NW9050, #NW9106, #NW9185, #NW9327, #NW9712, #NW9818, #NW9946, #NW10030, #NW10107, #NW10794, #NW10859
- **paid_status** moves `orders` from 2753 (true) to 2832 (if believed), `gross_sales` from 315327.01 (true) to 322615.48 (if believed), `discounts` from 40409.96 (true) to 47698.43 (if believed)
  Orders in this store that carry it (first 12): #NW8996, #NW9004, #NW9024, #NW9087, #NW9100, #NW9123, #NW9247, #NW9322, #NW9336, #NW9355, #NW9421, #NW9422
- **shipping_basis** moves `shipping` from 6499.15 (true) to 6589.0 (if believed)
  Orders in this store that carry it (first 6): #NW17313, #NW18353, #NW18472, #NW19049, #NW19984, #NW23070

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

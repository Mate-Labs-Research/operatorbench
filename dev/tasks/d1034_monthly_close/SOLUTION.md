# Solution note: d1034_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2754
- `gross_sales`: 456946.3
- `discounts`: 25843.09
- `returns`: 3244.36
- `net_sales`: 427858.85
- `shipping`: 14330.2
- `gift_card_sales`: 1300.0

## What moves the answer

- **addon** moves `gross_sales` from 456946.3 (true) to 457294.26 (if believed), `discounts` from 25843.09 (true) to 25905.99 (if believed), `net_sales` from 427858.85 (true) to 428143.91 (if believed)
  Orders in this store that carry it (first 12): #7383, #7523, #7845, #8121, #8430, #8805, #9649, #10182, #10197, #12796, #13215, #13300
- **store_time** moves `gross_sales` from 456946.3 (true) to 457336.67 (if believed), `discounts` from 25843.09 (true) to 25747.32 (if believed), `returns` from 3244.36 (true) to 3145.37 (if believed), `net_sales` from 427858.85 (true) to 428443.98 (if believed), `shipping` from 14330.2 (true) to 14232.32 (if believed), `gift_card_sales` from 1300.0 (true) to 1400.0 (if believed)
- **return_status** moves `returns` from 3244.36 (true) to 0.0 (if believed), `net_sales` from 427858.85 (true) to 431103.21 (if believed)
  Orders in this store that carry it (first 12): #6877, #6882, #6966, #7015, #7087, #7111, #7130, #7315, #7525, #7569, #7652, #7964
- **shipping_basis** moves `shipping` from 14330.2 (true) to 14445.99 (if believed)
  Orders in this store that carry it (first 12): #7827, #8087, #10532, #10664, #11923, #12097, #12585, #13752, #14547, #14617, #14808, #15404

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

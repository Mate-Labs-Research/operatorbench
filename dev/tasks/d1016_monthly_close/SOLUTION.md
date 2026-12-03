# Solution note: d1016_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2424
- `gross_sales`: 793196.44
- `discounts`: 85888.28
- `returns`: 13505.44
- `net_sales`: 693802.72
- `shipping`: 6095.34
- `gift_card_sales`: 1250.0

## What moves the answer

- **imported** moves `orders` from 2424 (true) to 2423 (if believed), `gross_sales` from 793196.44 (true) to 792728.69 (if believed), `discounts` from 85888.28 (true) to 85841.5 (if believed), `net_sales` from 693802.72 (true) to 693381.75 (if believed)
  Orders in this store that carry it (first 12): #2086, #2279, #3334, #4234, #5014, #5149, #5210, #5281, #5504, #6245, #6315, #6485
- **store_time** moves `orders` from 2424 (true) to 2442 (if believed), `gross_sales` from 793196.44 (true) to 795026.57 (if believed), `discounts` from 85888.28 (true) to 86321.88 (if believed), `returns` from 13505.44 (true) to 13823.01 (if believed), `net_sales` from 693802.72 (true) to 694881.68 (if believed), `shipping` from 6095.34 (true) to 6128.19 (if believed)
- **cancel_refund** moves `orders` from 2424 (true) to 2426 (if believed), `gross_sales` from 793196.44 (true) to 793913.14 (if believed), `discounts` from 85888.28 (true) to 86022.63 (if believed), `returns` from 13505.44 (true) to 14087.79 (if believed)
  Orders in this store that carry it (first 12): #1958, #2647, #4367, #5397, #6367, #7529, #8035, #9193, #9405, #9952, #11361, #11566
- **no_feed** moves `orders` from 2424 (true) to 2400 (if believed), `gross_sales` from 793196.44 (true) to 787742.69 (if believed), `discounts` from 85888.28 (true) to 85703.94 (if believed), `returns` from 13505.44 (true) to 6785.38 (if believed), `net_sales` from 693802.72 (true) to 695253.37 (if believed), `shipping` from 6095.34 (true) to 6057.32 (if believed)
  Orders in this store that carry it (first 12): #1727, #1731, #1732, #1733, #1734, #1736, #1737, #1738, #1739, #1740, #1741, #1742
- **paid_status** moves `orders` from 2424 (true) to 2724 (if believed), `gross_sales` from 793196.44 (true) to 859371.03 (if believed), `discounts` from 85888.28 (true) to 152062.87 (if believed)
  Orders in this store that carry it (first 12): #1725, #1731, #1738, #1750, #1762, #1765, #1770, #1785, #1788, #1818, #1869, #1888
- **shipping_basis** moves `shipping` from 6095.34 (true) to 6132.09 (if believed)
  Orders in this store that carry it (first 12): #1968, #5731, #7674, #11511, #12209, #15444, #16402, #16562, #18158, #18220, #19570, #20982

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

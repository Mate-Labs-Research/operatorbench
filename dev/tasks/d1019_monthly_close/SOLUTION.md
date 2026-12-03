# Solution note: d1019_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 235
- `gross_sales`: 56767.95
- `discounts`: 11889.57
- `returns`: 1158.74
- `net_sales`: 43719.64
- `shipping`: 832.98
- `gift_card_sales`: 75.0

## What moves the answer

- **store_time** moves `orders` from 235 (true) to 231 (if believed), `gross_sales` from 56767.95 (true) to 55879.63 (if believed), `discounts` from 11889.57 (true) to 11689.23 (if believed), `net_sales` from 43719.64 (true) to 43031.66 (if believed)
- **return_status** moves `returns` from 1158.74 (true) to 0.0 (if believed), `net_sales` from 43719.64 (true) to 44878.38 (if believed)
  Orders in this store that carry it (first 12): #1694, #1773, #1779, #1802, #1915, #2114, #2202, #2220, #2274, #2276, #2376, #2645
- **paid_status** moves `orders` from 235 (true) to 285 (if believed), `gross_sales` from 56767.95 (true) to 65931.34 (if believed), `discounts` from 11889.57 (true) to 21052.96 (if believed)
  Orders in this store that carry it (first 12): #1559, #1586, #1587, #1623, #1628, #1630, #1657, #1662, #1676, #1683, #1684, #1700

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

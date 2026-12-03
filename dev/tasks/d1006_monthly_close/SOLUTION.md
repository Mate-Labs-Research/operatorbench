# Solution note: d1006_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3261
- `gross_sales`: 327120.82
- `discounts`: 34616.2
- `returns`: 6794.49
- `net_sales`: 285710.13
- `shipping`: 4438.99
- `gift_card_sales`: 1425.0

## What moves the answer

- **failed_refund** moves `returns` from 6794.49 (true) to 6803.78 (if believed), `net_sales` from 285710.13 (true) to 285700.84 (if believed)
  Orders in this store that carry it (first 2): #12009, #25006
- **store_time** moves `orders` from 3261 (true) to 3251 (if believed), `gross_sales` from 327120.82 (true) to 325690.62 (if believed), `discounts` from 34616.2 (true) to 34472.82 (if believed), `returns` from 6794.49 (true) to 6857.37 (if believed), `net_sales` from 285710.13 (true) to 284360.43 (if believed), `shipping` from 4438.99 (true) to 4421.63 (if believed), `gift_card_sales` from 1425.0 (true) to 1400.0 (if believed)
- **cancel_refund** moves `orders` from 3261 (true) to 3270 (if believed), `gross_sales` from 327120.82 (true) to 328045.72 (if believed), `discounts` from 34616.2 (true) to 34697.45 (if believed), `returns` from 6794.49 (true) to 7455.49 (if believed), `net_sales` from 285710.13 (true) to 285892.78 (if believed), `shipping` from 4438.99 (true) to 4500.16 (if believed)
  Orders in this store that carry it (first 12): #7853, #8106, #8544, #8941, #8958, #10071, #10732, #11113, #11236, #11279, #11423, #11457
- **kept_refund** moves `returns` from 6794.49 (true) to 6942.3 (if believed), `net_sales` from 285710.13 (true) to 285562.32 (if believed)
  Orders in this store that carry it (first 12): #7793, #8164, #8815, #9889, #9933, #10430, #11478, #13428, #13828, #14458, #14515, #15338
- **return_status** moves `returns` from 6794.49 (true) to 6620.39 (if believed), `net_sales` from 285710.13 (true) to 285884.23 (if believed)
  Orders in this store that carry it (first 12): #6498, #7793, #7899, #8002, #8164, #8300, #8815, #9151, #9319, #9392, #9452, #9494
- **no_feed** moves `orders` from 3261 (true) to 3228 (if believed), `gross_sales` from 327120.82 (true) to 325492.07 (if believed), `discounts` from 34616.2 (true) to 34415.89 (if believed), `returns` from 6794.49 (true) to 5616.03 (if believed), `net_sales` from 285710.13 (true) to 285460.15 (if believed), `shipping` from 4438.99 (true) to 4391.39 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `orders` from 3261 (true) to 3355 (if believed), `gross_sales` from 327120.82 (true) to 333649.45 (if believed), `discounts` from 34616.2 (true) to 41144.83 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

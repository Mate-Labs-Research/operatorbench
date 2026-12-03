# Solution note: d1010_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 4925
- `gross_sales`: 360315.3
- `discounts`: 7639.4
- `returns`: 1476.71
- `net_sales`: 351199.19
- `shipping`: 40167.8
- `gift_card_sales`: 2625.0

## What moves the answer

- **store_time** moves `orders` from 4925 (true) to 4805 (if believed), `gross_sales` from 360315.3 (true) to 352876.71 (if believed), `discounts` from 7639.4 (true) to 7358.63 (if believed), `net_sales` from 351199.19 (true) to 344041.37 (if believed), `shipping` from 40167.8 (true) to 39230.45 (if believed), `gift_card_sales` from 2625.0 (true) to 2600.0 (if believed)
- **cancel_refund** moves `orders` from 4925 (true) to 4927 (if believed), `gross_sales` from 360315.3 (true) to 360504.3 (if believed), `discounts` from 7639.4 (true) to 7649.3 (if believed), `returns` from 1476.71 (true) to 1655.81 (if believed)
  Orders in this store that carry it (first 12): JUN7523, JUN8079, JUN8965, JUN9789, JUN10718, JUN11155, JUN12081, JUN15060, JUN17802, JUN17960, JUN18300, JUN19404
- **kept_refund** moves `returns` from 1476.71 (true) to 1502.71 (if believed), `net_sales` from 351199.19 (true) to 351173.19 (if believed)
  Orders in this store that carry it (first 4): JUN4648, JUN13953, JUN21124, JUN24267
- **return_status** moves `returns` from 1476.71 (true) to 0.0 (if believed), `net_sales` from 351199.19 (true) to 352675.9 (if believed)
  Orders in this store that carry it (first 12): JUN4707, JUN5509, JUN5531, JUN5765, JUN6041, JUN6587, JUN7235, JUN7281, JUN7356, JUN7368, JUN7494, JUN8080
- **no_feed** moves `orders` from 4925 (true) to 4921 (if believed), `gross_sales` from 360315.3 (true) to 360196.3 (if believed), `returns` from 1476.71 (true) to 993.71 (if believed), `net_sales` from 351199.19 (true) to 351563.19 (if believed), `shipping` from 40167.8 (true) to 40118.9 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `orders` from 4925 (true) to 5067 (if believed), `gross_sales` from 360315.3 (true) to 370423.96 (if believed), `discounts` from 7639.4 (true) to 17748.06 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

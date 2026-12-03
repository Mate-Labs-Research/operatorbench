# Solution note: d1037_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2750
- `gross_sales`: 526796.51
- `discounts`: 54451.96
- `returns`: 21867.05
- `net_sales`: 450477.5
- `shipping`: 9896.55
- `gift_card_sales`: 425.0

## What moves the answer

- **store_time** moves `orders` from 2750 (true) to 2741 (if believed), `gross_sales` from 526796.51 (true) to 522468.05 (if believed), `discounts` from 54451.96 (true) to 54619.09 (if believed), `returns` from 21867.05 (true) to 21740.99 (if believed), `net_sales` from 450477.5 (true) to 446107.97 (if believed), `shipping` from 9896.55 (true) to 9906.5 (if believed), `gift_card_sales` from 425.0 (true) to 525.0 (if believed)
- **cancel_refund** moves `orders` from 2750 (true) to 2752 (if believed), `gross_sales` from 526796.51 (true) to 527186.51 (if believed), `returns` from 21867.05 (true) to 22257.05 (if believed)
  Orders in this store that carry it (first 12): WS-5921, WS-6321, WS-6612, WS-9829, WS-9865, WS-10031, WS-11795, WS-12189, WS-12434, WS-13858, WS-13898, WS-15306
- **kept_refund** moves `returns` from 21867.05 (true) to 22903.07 (if believed), `net_sales` from 450477.5 (true) to 449441.48 (if believed)
  Orders in this store that carry it (first 12): WS-5499, WS-5507, WS-5636, WS-5722, WS-5896, WS-6051, WS-6115, WS-6302, WS-7310, WS-7823, WS-8098, WS-8123
- **return_status** moves `returns` from 21867.05 (true) to 22903.07 (if believed), `net_sales` from 450477.5 (true) to 449441.48 (if believed)
  Orders in this store that carry it (first 12): WS-5499, WS-5507, WS-5636, WS-5722, WS-5896, WS-6051, WS-6115, WS-6302, WS-7310, WS-7823, WS-8098, WS-8123
- **no_feed** moves `orders` from 2750 (true) to 2746 (if believed), `gross_sales` from 526796.51 (true) to 526446.02 (if believed), `discounts` from 54451.96 (true) to 54414.99 (if believed), `returns` from 21867.05 (true) to 21609.71 (if believed), `net_sales` from 450477.5 (true) to 450421.32 (if believed), `shipping` from 9896.55 (true) to 9858.65 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `orders` from 2750 (true) to 2853 (if believed), `gross_sales` from 526796.51 (true) to 539110.63 (if believed), `discounts` from 54451.96 (true) to 66766.08 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

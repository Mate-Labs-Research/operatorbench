# Solution note: d1029_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3129
- `gross_sales`: 380740.34
- `discounts`: 92468.9
- `returns`: 19997.99
- `net_sales`: 268273.45
- `shipping`: 15940.97
- `gift_card_sales`: 1100.0

## What moves the answer

- **store_time** moves `orders` from 3129 (true) to 3104 (if believed), `gross_sales` from 380740.34 (true) to 378394.41 (if believed), `discounts` from 92468.9 (true) to 91352.28 (if believed), `returns` from 19997.99 (true) to 20012.39 (if believed), `net_sales` from 268273.45 (true) to 267029.74 (if believed), `shipping` from 15940.97 (true) to 15822.77 (if believed)
- **kept_refund** moves `returns` from 19997.99 (true) to 20955.45 (if believed), `net_sales` from 268273.45 (true) to 267315.99 (if believed)
  Orders in this store that carry it (first 12): #9353, #9418, #9422, #9501, #9504, #9565, #9732, #9793, #9810, #9881, #9883, #10027
- **return_status** moves `returns` from 19997.99 (true) to 20930.26 (if believed), `net_sales` from 268273.45 (true) to 267341.18 (if believed)
  Orders in this store that carry it (first 12): #9353, #9418, #9422, #9501, #9504, #9565, #9732, #9758, #9793, #9802, #9810, #9881
- **no_feed** moves `orders` from 3129 (true) to 3125 (if believed), `gross_sales` from 380740.34 (true) to 380548.4 (if believed), `discounts` from 92468.9 (true) to 92448.65 (if believed), `returns` from 19997.99 (true) to 17919.55 (if believed), `net_sales` from 268273.45 (true) to 270180.2 (if believed), `shipping` from 15940.97 (true) to 15922.51 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `orders` from 3129 (true) to 3205 (if believed), `gross_sales` from 380740.34 (true) to 389620.56 (if believed), `discounts` from 92468.9 (true) to 101349.12 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

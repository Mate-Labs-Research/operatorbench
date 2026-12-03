# Solution note: d1030_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2097
- `gross_sales`: 964214.67
- `discounts`: 37246.4
- `returns`: 5044.3
- `net_sales`: 921923.97
- `shipping`: 4709.05
- `gift_card_sales`: 300.0

## What moves the answer

- **imported** moves `orders` from 2097 (true) to 2096 (if believed), `gross_sales` from 964214.67 (true) to 964139.32 (if believed), `net_sales` from 921923.97 (true) to 921848.62 (if believed), `shipping` from 4709.05 (true) to 4696.1 (if believed)
  Orders in this store that carry it (first 12): #5576, #6559, #8678, #8916, #10440, #10707, #11553, #17096, #18998, #19216, #19834, #19913
- **store_time** moves `gross_sales` from 964214.67 (true) to 965306.81 (if believed), `discounts` from 37246.4 (true) to 37474.12 (if believed), `net_sales` from 921923.97 (true) to 922788.39 (if believed), `shipping` from 4709.05 (true) to 4670.2 (if believed)
- **cancel_refund** moves `orders` from 2097 (true) to 2100 (if believed), `gross_sales` from 964214.67 (true) to 964805.17 (if believed), `returns` from 5044.3 (true) to 5634.8 (if believed)
  Orders in this store that carry it (first 12): #4523, #4845, #5607, #5874, #8918, #9404, #10316, #11103, #12142, #12367, #14648, #21879
- **no_feed** moves `orders` from 2097 (true) to 2076 (if believed), `gross_sales` from 964214.67 (true) to 957009.04 (if believed), `discounts` from 37246.4 (true) to 36746.51 (if believed), `returns` from 5044.3 (true) to 1387.31 (if believed), `net_sales` from 921923.97 (true) to 918875.22 (if believed), `shipping` from 4709.05 (true) to 4670.2 (if believed)
  Orders in this store that carry it (first 12): #4432, #4433, #4434, #4435, #4437, #4441, #4452, #4453, #4454, #4455, #4456, #4457
- **paid_status** moves `orders` from 2097 (true) to 2230 (if believed), `gross_sales` from 964214.67 (true) to 995211.24 (if believed), `discounts` from 37246.4 (true) to 68242.97 (if believed)
  Orders in this store that carry it (first 12): #4495, #4511, #4531, #4569, #4570, #4691, #4699, #4701, #4724, #4729, #4735, #4739
- **shipping_basis** moves `shipping` from 4709.05 (true) to 4722.0 (if believed)
  Orders in this store that carry it (first 6): #4936, #6102, #8190, #12056, #14502, #22491

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

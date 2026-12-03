# Solution note: d1023_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2660
- `gross_sales`: 260811.0
- `discounts`: 19459.39
- `returns`: 10310.37
- `net_sales`: 231041.24
- `shipping`: 10775.6
- `gift_card_sales`: 1750.0

## What moves the answer

- **imported** moves `orders` from 2660 (true) to 2659 (if believed), `gross_sales` from 260811.0 (true) to 260556.02 (if believed), `discounts` from 19459.39 (true) to 19433.89 (if believed), `net_sales` from 231041.24 (true) to 230811.76 (if believed)
  Orders in this store that carry it (first 12): #5695, #5696, #5697, #5698, #5699, #5700, #5701, #5702, #5703, #5704, #5705, #5706
- **store_time** moves `orders` from 2660 (true) to 2650 (if believed), `gross_sales` from 260811.0 (true) to 260198.14 (if believed), `discounts` from 19459.39 (true) to 19369.1 (if believed), `returns` from 10310.37 (true) to 10274.38 (if believed), `net_sales` from 231041.24 (true) to 230554.66 (if believed), `shipping` from 10775.6 (true) to 10769.77 (if believed)
- **cancel_refund** moves `orders` from 2660 (true) to 2663 (if believed), `gross_sales` from 260811.0 (true) to 260970.96 (if believed), `discounts` from 19459.39 (true) to 19475.59 (if believed), `returns` from 10310.37 (true) to 10454.13 (if believed), `shipping` from 10775.6 (true) to 10780.59 (if believed)
  Orders in this store that carry it (first 8): #9361, #10670, #12516, #12569, #14828, #18291, #19205, #19987
- **kept_refund** moves `returns` from 10310.37 (true) to 10752.18 (if believed), `net_sales` from 231041.24 (true) to 230599.43 (if believed)
  Orders in this store that carry it (first 12): #8172, #9613, #9832, #9977, #10461, #10653, #10932, #11049, #11052, #11065, #12239, #12641
- **return_status** moves `returns` from 10310.37 (true) to 10719.7 (if believed), `net_sales` from 231041.24 (true) to 230631.91 (if believed)
  Orders in this store that carry it (first 12): #8172, #8227, #9025, #9613, #9832, #9977, #10461, #10518, #10653, #10932, #11049, #11052
- **no_feed** moves `returns` from 10310.37 (true) to 10212.39 (if believed), `net_sales` from 231041.24 (true) to 231139.22 (if believed)
  Orders in this store that carry it (first 12): #8915, #9415, #11263, #13951, #14155, #14864, #16175, #16202, #16870, #18040, #18740, #19037
- **paid_status** moves `orders` from 2660 (true) to 2665 (if believed), `gross_sales` from 260811.0 (true) to 261138.94 (if believed), `discounts` from 19459.39 (true) to 19787.33 (if believed)
  Orders in this store that carry it (first 12): #9520, #9886, #9922, #10334, #12220, #12493, #12900, #14115, #14149, #14189, #15467, #15683
- **shipping_basis** moves `shipping` from 10775.6 (true) to 10805.5 (if believed)
  Orders in this store that carry it (first 5): #8096, #9653, #12625, #13948, #21059

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

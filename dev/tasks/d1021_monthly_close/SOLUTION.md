# Solution note: d1021_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3447
- `gross_sales`: 367309.57
- `discounts`: 58203.2
- `returns`: 430.74
- `net_sales`: 308675.63
- `shipping`: 10077.36
- `gift_card_sales`: 550.0

## What moves the answer

- **store_time** moves `orders` from 3447 (true) to 3433 (if believed), `gross_sales` from 367309.57 (true) to 365565.21 (if believed), `discounts` from 58203.2 (true) to 57025.04 (if believed), `net_sales` from 308675.63 (true) to 308109.43 (if believed), `shipping` from 10077.36 (true) to 10060.83 (if believed)
- **return_status** moves `returns` from 430.74 (true) to 405.58 (if believed), `net_sales` from 308675.63 (true) to 308700.79 (if believed)
  Orders in this store that carry it (first 12): #7811, #8562, #11713, #13080, #15004, #16236, #17243, #19910, #20025, #20316, #22247, #23607
- **paid_status** moves `orders` from 3447 (true) to 3725 (if believed), `gross_sales` from 367309.57 (true) to 393892.09 (if believed), `discounts` from 58203.2 (true) to 84785.72 (if believed)
  Orders in this store that carry it (first 12): #6126, #6127, #6130, #6133, #6142, #6159, #6162, #6193, #6196, #6204, #6212, #6229

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

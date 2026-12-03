# Solution note: d1040_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 369
- `gross_sales`: 31667.97
- `discounts`: 940.05
- `returns`: 445.77
- `net_sales`: 30282.15
- `shipping`: 3727.31
- `gift_card_sales`: 0.0

## What moves the answer

- **store_time** moves `orders` from 369 (true) to 370 (if believed), `gross_sales` from 31667.97 (true) to 31976.77 (if believed), `net_sales` from 30282.15 (true) to 30590.95 (if believed), `shipping` from 3727.31 (true) to 3676.23 (if believed)
- **test_flag** moves `orders` from 369 (true) to 370 (if believed), `gross_sales` from 31667.97 (true) to 31695.96 (if believed), `net_sales` from 30282.15 (true) to 30310.14 (if believed), `shipping` from 3727.31 (true) to 3738.46 (if believed)
  Orders in this store that carry it (first 12): 9299, 9444, 9589, 10009, 10062, 10086, 10178, 10317, 10416, 10777, 10799, 10944
- **return_status** moves `returns` from 445.77 (true) to 0.0 (if believed), `net_sales` from 30282.15 (true) to 30727.92 (if believed)
  Orders in this store that carry it (first 12): 9110, 9148, 9192, 9204, 9250, 9265, 9301, 9311, 9329, 9349, 9375, 9430
- **paid_status** moves `orders` from 369 (true) to 370 (if believed), `gross_sales` from 31667.97 (true) to 31699.97 (if believed), `discounts` from 940.05 (true) to 972.05 (if believed)
  Orders in this store that carry it (first 12): 9157, 9589, 9841, 10148, 10317, 10777, 10944, 11210, 11348, 11434, 11518, 11692

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

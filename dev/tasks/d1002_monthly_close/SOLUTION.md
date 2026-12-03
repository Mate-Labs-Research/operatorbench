# Solution note: d1002_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2555
- `gross_sales`: 128785.2
- `discounts`: 8927.75
- `returns`: 1654.42
- `net_sales`: 118203.03
- `shipping`: 12322.95
- `gift_card_sales`: 125.0

## What moves the answer

- **failed_refund** moves `returns` from 1654.42 (true) to 1745.78 (if believed), `net_sales` from 118203.03 (true) to 118111.67 (if believed)
  Orders in this store that carry it (first 3): #10746, #18163, #23349
- **store_time** moves `orders` from 2555 (true) to 2558 (if believed), `gross_sales` from 128785.2 (true) to 128932.19 (if believed), `discounts` from 8927.75 (true) to 8983.83 (if believed), `net_sales` from 118203.03 (true) to 118293.94 (if believed), `shipping` from 12322.95 (true) to 12331.9 (if believed)
- **cancel_refund** moves `orders` from 2555 (true) to 2561 (if believed), `gross_sales` from 128785.2 (true) to 129027.3 (if believed), `discounts` from 8927.75 (true) to 8977.95 (if believed), `returns` from 1654.42 (true) to 1876.92 (if believed), `net_sales` from 118203.03 (true) to 118172.43 (if believed), `shipping` from 12322.95 (true) to 12362.83 (if believed)
  Orders in this store that carry it (first 12): #7229, #7909, #8374, #8435, #9199, #9436, #9889, #10091, #10234, #10808, #10948, #11165
- **kept_refund** moves `returns` from 1654.42 (true) to 1662.52 (if believed), `net_sales` from 118203.03 (true) to 118194.93 (if believed)
  Orders in this store that carry it (first 4): #7946, #10778, #23831, #24429
- **return_status** moves `returns` from 1654.42 (true) to 1662.52 (if believed), `net_sales` from 118203.03 (true) to 118194.93 (if believed)
  Orders in this store that carry it (first 4): #7946, #10778, #23831, #24429
- **no_feed** moves `returns` from 1654.42 (true) to 1615.72 (if believed), `net_sales` from 118203.03 (true) to 118241.73 (if believed)
  Orders in this store that carry it (first 12): #6882, #6891, #7003, #7049, #7052, #7078, #7119, #7125, #7184, #7194, #7309, #7498
- **paid_status** moves `orders` from 2555 (true) to 2812 (if believed), `gross_sales` from 128785.2 (true) to 154421.35 (if believed), `discounts` from 8927.75 (true) to 34563.9 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

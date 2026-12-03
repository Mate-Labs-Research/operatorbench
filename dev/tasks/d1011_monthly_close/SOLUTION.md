# Solution note: d1011_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2541
- `gross_sales`: 174653.58
- `discounts`: 17576.54
- `returns`: 27238.86
- `net_sales`: 129838.18
- `shipping`: 24194.47
- `gift_card_sales`: 675.0

## What moves the answer

- **store_time** moves `orders` from 2541 (true) to 2539 (if believed), `gross_sales` from 174653.58 (true) to 175160.82 (if believed), `discounts` from 17576.54 (true) to 17644.4 (if believed), `returns` from 27238.86 (true) to 26967.41 (if believed), `net_sales` from 129838.18 (true) to 130549.01 (if believed), `shipping` from 24194.47 (true) to 24176.49 (if believed)
- **cancel_refund** moves `orders` from 2541 (true) to 2543 (if believed), `gross_sales` from 174653.58 (true) to 174700.58 (if believed), `returns` from 27238.86 (true) to 27285.86 (if believed), `shipping` from 24194.47 (true) to 24210.41 (if believed)
  Orders in this store that carry it (first 12): #1610, #1728, #2002, #2188, #2594, #3003, #3146, #3429, #3699, #4060, #4399, #5360
- **kept_refund** moves `returns` from 27238.86 (true) to 28826.46 (if believed), `net_sales` from 129838.18 (true) to 128250.58 (if believed)
  Orders in this store that carry it (first 12): #1420, #1475, #1583, #1628, #1638, #1652, #1670, #1697, #1739, #1831, #1979, #1988
- **return_status** moves `returns` from 27238.86 (true) to 0.0 (if believed), `net_sales` from 129838.18 (true) to 157077.04 (if believed)
  Orders in this store that carry it (first 12): #1371, #1374, #1375, #1381, #1382, #1384, #1389, #1399, #1403, #1405, #1423, #1424
- **no_feed** moves `orders` from 2541 (true) to 2515 (if believed), `gross_sales` from 174653.58 (true) to 173126.33 (if believed), `discounts` from 17576.54 (true) to 17407.76 (if believed), `returns` from 27238.86 (true) to 26062.25 (if believed), `net_sales` from 129838.18 (true) to 129656.32 (if believed), `shipping` from 24194.47 (true) to 23852.74 (if believed)
  Orders in this store that carry it (first 12): #1406, #1461, #1471, #1511, #1514, #1519, #1524, #1595, #1626, #1644, #1649, #1661
- **paid_status** moves `orders` from 2541 (true) to 2811 (if believed), `gross_sales` from 174653.58 (true) to 202684.99 (if believed), `discounts` from 17576.54 (true) to 45607.95 (if believed)
  Orders in this store that carry it (first 12): #1372, #1414, #1435, #1439, #1464, #1517, #1542, #1564, #1580, #1581, #1593, #1603
- **shipping_basis** moves `shipping` from 24194.47 (true) to 24232.98 (if believed)
  Orders in this store that carry it (first 12): #1489, #3001, #4760, #6020, #6024, #6894, #10248, #10555, #10905, #14958, #15127, #15327

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

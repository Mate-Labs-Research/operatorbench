# Solution note: d1007_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 3498
- `gross_sales`: 289219.27
- `discounts`: 45353.03
- `returns`: 20069.01
- `net_sales`: 223797.23
- `shipping`: 20793.85
- `gift_card_sales`: 2000.0

## What moves the answer

- **failed_refund** moves `returns` from 20069.01 (true) to 20109.81 (if believed), `net_sales` from 223797.23 (true) to 223756.43 (if believed)
  Orders in this store that carry it (first 4): #13173, #15936, #17113, #19918
- **store_time** moves `orders` from 3498 (true) to 3486 (if believed), `gross_sales` from 289219.27 (true) to 288349.13 (if believed), `discounts` from 45353.03 (true) to 45295.06 (if believed), `returns` from 20069.01 (true) to 19971.33 (if believed), `net_sales` from 223797.23 (true) to 223082.74 (if believed), `shipping` from 20793.85 (true) to 20716.05 (if believed), `gift_card_sales` from 2000.0 (true) to 1975.0 (if believed)
- **cancel_refund** moves `orders` from 3498 (true) to 3499 (if believed), `gross_sales` from 289219.27 (true) to 289261.27 (if believed), `discounts` from 45353.03 (true) to 45361.43 (if believed), `returns` from 20069.01 (true) to 20102.61 (if believed), `shipping` from 20793.85 (true) to 20800.8 (if believed)
  Orders in this store that carry it (first 7): #2510, #10357, #12127, #13144, #16841, #19349, #22140
- **kept_refund** moves `returns` from 20069.01 (true) to 21429.95 (if believed), `net_sales` from 223797.23 (true) to 222436.29 (if believed)
  Orders in this store that carry it (first 12): #1809, #1921, #2460, #2526, #2649, #2705, #2748, #2798, #3012, #3039, #3178, #3462
- **return_status** moves `returns` from 20069.01 (true) to 20020.76 (if believed), `net_sales` from 223797.23 (true) to 223845.48 (if believed)
  Orders in this store that carry it (first 12): #1809, #1921, #1962, #2001, #2037, #2132, #2139, #2437, #2460, #2526, #2571, #2649
- **no_feed** moves `returns` from 20069.01 (true) to 19791.84 (if believed), `net_sales` from 223797.23 (true) to 224074.4 (if believed)
  Orders in this store that carry it (first 12): #1858, #2116, #3549, #3957, #4174, #4221, #4437, #5653, #6882, #7973, #9362, #9556
- **paid_status** moves `orders` from 3498 (true) to 3655 (if believed), `gross_sales` from 289219.27 (true) to 300478.72 (if believed), `discounts` from 45353.03 (true) to 56612.48 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

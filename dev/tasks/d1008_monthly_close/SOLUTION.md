# Solution note: d1008_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2653
- `gross_sales`: 523569.61
- `discounts`: 84955.79
- `returns`: 92275.13
- `net_sales`: 346338.69
- `shipping`: 12165.1
- `gift_card_sales`: 975.0

## What moves the answer

- **imported** moves `orders` from 2653 (true) to 2651 (if believed), `gross_sales` from 523569.61 (true) to 522959.12 (if believed), `discounts` from 84955.79 (true) to 84970.79 (if believed), `net_sales` from 346338.69 (true) to 345713.2 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `orders` from 2653 (true) to 2660 (if believed), `gross_sales` from 523569.61 (true) to 527612.44 (if believed), `discounts` from 84955.79 (true) to 85191.41 (if believed), `returns` from 92275.13 (true) to 93073.14 (if believed), `net_sales` from 346338.69 (true) to 349347.89 (if believed), `shipping` from 12165.1 (true) to 12155.15 (if believed)
- **test_flag** moves `orders` from 2653 (true) to 2654 (if believed), `gross_sales` from 523569.61 (true) to 523688.4 (if believed), `net_sales` from 346338.69 (true) to 346457.48 (if believed)
  Orders in this store that carry it (first 12): #11179, #12387, #12905, #13216, #14119, #16153, #21565, #22388, #22697, #23387, #24270, #27378
- **kept_refund** moves `returns` from 92275.13 (true) to 96665.03 (if believed), `net_sales` from 346338.69 (true) to 341948.79 (if believed)
  Orders in this store that carry it (first 12): #9230, #9294, #9459, #9460, #9601, #9691, #9727, #9740, #9762, #9832, #9874, #9989
- **return_status** moves `returns` from 92275.13 (true) to 0.0 (if believed), `net_sales` from 346338.69 (true) to 438613.82 (if believed)
  Orders in this store that carry it (first 12): #9229, #9242, #9251, #9257, #9262, #9296, #9300, #9302, #9305, #9318, #9320, #9322
- **no_feed** moves `returns` from 92275.13 (true) to 91779.07 (if believed), `net_sales` from 346338.69 (true) to 346834.75 (if believed)
  Orders in this store that carry it (first 12): #9598, #9615, #9685, #9804, #10036, #10574, #10806, #10953, #12169, #12733, #12870, #13019
- **paid_status** moves `orders` from 2653 (true) to 2676 (if believed), `gross_sales` from 523569.61 (true) to 528068.96 (if believed), `discounts` from 84955.79 (true) to 89455.14 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435
- **shipping_basis** moves `shipping` from 12165.1 (true) to 12175.05 (if believed)
  Orders in this store that carry it (first 1): #24504

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

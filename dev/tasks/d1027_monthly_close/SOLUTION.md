# Solution note: d1027_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 794
- `gross_sales`: 96290.79
- `discounts`: 9177.4
- `returns`: 5337.15
- `net_sales`: 81776.24
- `shipping`: 2608.94
- `gift_card_sales`: 425.0

## What moves the answer

- **store_time** moves `orders` from 794 (true) to 793 (if believed), `gross_sales` from 96290.79 (true) to 96127.83 (if believed), `discounts` from 9177.4 (true) to 9320.45 (if believed), `net_sales` from 81776.24 (true) to 81470.23 (if believed), `shipping` from 2608.94 (true) to 2600.24 (if believed)
- **cancel_refund** moves `orders` from 794 (true) to 795 (if believed), `gross_sales` from 96290.79 (true) to 96587.73 (if believed), `returns` from 5337.15 (true) to 5634.09 (if believed)
  Orders in this store that carry it (first 1): #2961
- **kept_refund** moves `returns` from 5337.15 (true) to 5399.78 (if believed), `net_sales` from 81776.24 (true) to 81713.61 (if believed)
  Orders in this store that carry it (first 7): #1772, #2339, #2685, #3419, #3458, #5844, #6628
- **return_status** moves `returns` from 5337.15 (true) to 0.0 (if believed), `net_sales` from 81776.24 (true) to 87113.39 (if believed)
  Orders in this store that carry it (first 12): #1172, #1218, #1237, #1240, #1345, #1348, #1365, #1388, #1395, #1439, #1442, #1446
- **no_feed** moves `orders` from 794 (true) to 787 (if believed), `gross_sales` from 96290.79 (true) to 96025.89 (if believed), `discounts` from 9177.4 (true) to 9153.49 (if believed), `returns` from 5337.15 (true) to 4401.53 (if believed), `net_sales` from 81776.24 (true) to 82470.87 (if believed), `shipping` from 2608.94 (true) to 2540.36 (if believed)
  Orders in this store that carry it (first 12): #1171, #1185, #1187, #1193, #1202, #1224, #1235, #1237, #1240, #1242, #1250, #1252
- **paid_status** moves `orders` from 794 (true) to 810 (if believed), `gross_sales` from 96290.79 (true) to 97427.59 (if believed), `discounts` from 9177.4 (true) to 10314.2 (if believed)
  Orders in this store that carry it (first 12): #1292, #1490, #1597, #1762, #1778, #1795, #2015, #2203, #2267, #2524, #2549, #2604

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

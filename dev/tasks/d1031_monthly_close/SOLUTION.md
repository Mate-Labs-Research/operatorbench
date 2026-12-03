# Solution note: d1031_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 2899
- `gross_sales`: 1041561.52
- `discounts`: 145814.85
- `returns`: 131129.19
- `net_sales`: 764617.48
- `shipping`: 8014.85
- `gift_card_sales`: 600.0

## What moves the answer

- **typed_payment** moves `orders` from 2899 (true) to 2900 (if believed), `gross_sales` from 1041561.52 (true) to 1042147.42 (if believed), `net_sales` from 764617.48 (true) to 765203.38 (if believed)
  Orders in this store that carry it (first 2): #13331, #22613
- **store_time** moves `orders` from 2899 (true) to 2889 (if believed), `gross_sales` from 1041561.52 (true) to 1041823.85 (if believed), `discounts` from 145814.85 (true) to 143710.88 (if believed), `returns` from 131129.19 (true) to 131640.32 (if believed), `net_sales` from 764617.48 (true) to 766472.65 (if believed), `shipping` from 8014.85 (true) to 7981.86 (if believed)
- **cancel_refund** moves `orders` from 2899 (true) to 2903 (if believed), `gross_sales` from 1041561.52 (true) to 1043695.97 (if believed), `discounts` from 145814.85 (true) to 146015.3 (if believed), `returns` from 131129.19 (true) to 133063.19 (if believed), `shipping` from 8014.85 (true) to 8019.84 (if believed)
  Orders in this store that carry it (first 12): #8993, #10011, #10546, #11502, #12888, #13112, #13677, #14908, #15572, #16193, #16738, #19243
- **kept_refund** moves `returns` from 131129.19 (true) to 136955.65 (if believed), `net_sales` from 764617.48 (true) to 758791.02 (if believed)
  Orders in this store that carry it (first 12): #8602, #8648, #8702, #8716, #8795, #9022, #9064, #9127, #9130, #9183, #9185, #9313
- **return_status** moves `returns` from 131129.19 (true) to 0.0 (if believed), `net_sales` from 764617.48 (true) to 895746.67 (if believed)
  Orders in this store that carry it (first 12): #8590, #8591, #8597, #8600, #8604, #8609, #8625, #8629, #8631, #8633, #8642, #8644
- **no_feed** moves `orders` from 2899 (true) to 2835 (if believed), `gross_sales` from 1041561.52 (true) to 1020625.29 (if believed), `discounts` from 145814.85 (true) to 142777.73 (if believed), `returns` from 131129.19 (true) to 113654.22 (if believed), `net_sales` from 764617.48 (true) to 764193.34 (if believed), `shipping` from 8014.85 (true) to 7866.08 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `orders` from 2899 (true) to 3039 (if believed), `gross_sales` from 1041561.52 (true) to 1072546.37 (if believed), `discounts` from 145814.85 (true) to 176213.8 (if believed), `net_sales` from 764617.48 (true) to 765203.38 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

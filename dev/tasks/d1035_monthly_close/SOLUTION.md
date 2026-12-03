# Solution note: d1035_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2129
- `gross_sales`: 3230981.02
- `discounts`: 349231.24
- `returns`: 270969.23
- `net_sales`: 2610780.55
- `shipping`: 8574.0
- `gift_card_sales`: 975.0

## What moves the answer

- **store_time** moves `orders` from 2129 (true) to 2121 (if believed), `gross_sales` from 3230981.02 (true) to 3227159.37 (if believed), `discounts` from 349231.24 (true) to 348714.51 (if believed), `returns` from 270969.23 (true) to 270209.38 (if believed), `net_sales` from 2610780.55 (true) to 2608235.48 (if believed), `shipping` from 8574.0 (true) to 8476.83 (if believed)
- **kept_refund** moves `returns` from 270969.23 (true) to 278657.99 (if believed), `net_sales` from 2610780.55 (true) to 2603091.79 (if believed)
  Orders in this store that carry it (first 12): #8604, #8856, #8857, #8882, #8954, #8966, #9030, #9522, #9597, #9651, #9948, #9964
- **return_status** moves `returns` from 270969.23 (true) to 273357.2 (if believed), `net_sales` from 2610780.55 (true) to 2608392.58 (if believed)
  Orders in this store that carry it (first 12): #8418, #8423, #8604, #8791, #8856, #8857, #8882, #8954, #8966, #8986, #9030, #9257
- **no_feed** moves `orders` from 2129 (true) to 2059 (if believed), `gross_sales` from 3230981.02 (true) to 3144898.69 (if believed), `discounts` from 349231.24 (true) to 339244.56 (if believed), `returns` from 270969.23 (true) to 178732.27 (if believed), `net_sales` from 2610780.55 (true) to 2626921.86 (if believed), `shipping` from 8574.0 (true) to 8228.86 (if believed)
  Orders in this store that carry it (first 12): #8410, #8411, #8415, #8418, #8422, #8423, #8427, #8430, #8431, #8432, #8435, #8436
- **paid_status** moves `orders` from 2129 (true) to 2159 (if believed), `gross_sales` from 3230981.02 (true) to 3256964.05 (if believed), `discounts` from 349231.24 (true) to 375214.27 (if believed)
  Orders in this store that carry it (first 12): #8407, #8425, #8442, #8446, #8459, #8477, #8522, #8542, #8607, #8610, #8615, #8631
- **shipping_basis** moves `shipping` from 8574.0 (true) to 8651.85 (if believed)
  Orders in this store that carry it (first 12): #8464, #8550, #9147, #9649, #11913, #12477, #13716, #14251, #15118, #15197, #15460, #16199

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

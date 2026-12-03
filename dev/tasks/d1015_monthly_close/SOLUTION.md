# Solution note: d1015_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 4249
- `gross_sales`: 276822.19
- `discounts`: 14594.96
- `returns`: 25859.42
- `net_sales`: 236367.81
- `shipping`: 32287.44
- `gift_card_sales`: 850.0

## What moves the answer

- **store_time** moves `orders` from 4249 (true) to 4243 (if believed), `gross_sales` from 276822.19 (true) to 274489.53 (if believed), `discounts` from 14594.96 (true) to 14658.11 (if believed), `returns` from 25859.42 (true) to 25596.06 (if believed), `net_sales` from 236367.81 (true) to 234235.36 (if believed), `shipping` from 32287.44 (true) to 32390.61 (if believed), `gift_card_sales` from 850.0 (true) to 825.0 (if believed)
- **cancel_refund** moves `orders` from 4249 (true) to 4256 (if believed), `gross_sales` from 276822.19 (true) to 277075.29 (if believed), `discounts` from 14594.96 (true) to 14604.96 (if believed), `returns` from 25859.42 (true) to 26102.52 (if believed), `shipping` from 32287.44 (true) to 32310.06 (if believed)
  Orders in this store that carry it (first 12): #5739, #6031, #6708, #7560, #7649, #7783, #8137, #8456, #9389, #9758, #9796, #10066
- **kept_refund** moves `returns` from 25859.42 (true) to 25978.24 (if believed), `net_sales` from 236367.81 (true) to 236248.99 (if believed)
  Orders in this store that carry it (first 12): #5699, #5875, #5930, #6210, #6836, #7388, #7722, #7775, #8312, #8436, #8679, #8872
- **return_status** moves `returns` from 25859.42 (true) to 25978.24 (if believed), `net_sales` from 236367.81 (true) to 236248.99 (if believed)
  Orders in this store that carry it (first 12): #5699, #5875, #5930, #6210, #6836, #7388, #7722, #7775, #8312, #8436, #8679, #8872
- **no_feed** moves `orders` from 4249 (true) to 3701 (if believed), `gross_sales` from 276822.19 (true) to 253906.69 (if believed), `discounts` from 14594.96 (true) to 13521.11 (if believed), `returns` from 25859.42 (true) to 6821.48 (if believed), `net_sales` from 236367.81 (true) to 233564.1 (if believed), `shipping` from 32287.44 (true) to 27976.55 (if believed)
  Orders in this store that carry it (first 12): #5697, #5698, #5699, #5701, #5704, #5705, #5706, #5708, #5710, #5711, #5712, #5713
- **paid_status** moves `orders` from 4249 (true) to 4266 (if believed), `gross_sales` from 276822.19 (true) to 277476.13 (if believed), `discounts` from 14594.96 (true) to 15248.9 (if believed)
  Orders in this store that carry it (first 12): #6587, #6660, #7106, #7254, #7976, #8234, #8331, #8837, #9087, #9323, #10538, #10755
- **shipping_basis** moves `shipping` from 32287.44 (true) to 32296.38 (if believed)
  Orders in this store that carry it (first 11): #6600, #9315, #9569, #10270, #13397, #19321, #24789, #26255, #27452, #31476, #32424

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

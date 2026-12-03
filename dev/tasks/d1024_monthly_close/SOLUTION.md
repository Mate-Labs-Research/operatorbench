# Solution note: d1024_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 771
- `gross_sales`: 94458.12
- `discounts`: 16971.35
- `returns`: 778.19
- `net_sales`: 76708.58
- `shipping`: 3124.15
- `gift_card_sales`: 975.0

## What moves the answer

- **store_time** moves `orders` from 771 (true) to 764 (if believed), `gross_sales` from 94458.12 (true) to 93622.83 (if believed), `discounts` from 16971.35 (true) to 16855.5 (if believed), `net_sales` from 76708.58 (true) to 75989.14 (if believed), `shipping` from 3124.15 (true) to 3096.25 (if believed)
- **kept_refund** moves `returns` from 778.19 (true) to 1159.29 (if believed), `net_sales` from 76708.58 (true) to 76327.48 (if believed)
  Orders in this store that carry it (first 12): #4920, #5341, #6007, #6118, #6625, #6851, #6910, #7034, #7137, #7628, #8004, #8760
- **return_status** moves `returns` from 778.19 (true) to 989.83 (if believed), `net_sales` from 76708.58 (true) to 76496.94 (if believed)
  Orders in this store that carry it (first 12): #4347, #4371, #4555, #4920, #4933, #5180, #5341, #5686, #6007, #6118, #6625, #6660
- **paid_status** moves `orders` from 771 (true) to 786 (if believed), `gross_sales` from 94458.12 (true) to 95449.36 (if believed), `discounts` from 16971.35 (true) to 17962.59 (if believed)
  Orders in this store that carry it (first 12): #4491, #4506, #4539, #4554, #4597, #4691, #4692, #4722, #4795, #4828, #4833, #4914

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

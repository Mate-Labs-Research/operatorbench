# Solution note: d1018_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 964
- `gross_sales`: 408194.88
- `discounts`: 62662.8
- `returns`: 32802.48
- `net_sales`: 312729.6
- `shipping`: 6053.64
- `gift_card_sales`: 575.0

## What moves the answer

- **store_time** moves `orders` from 964 (true) to 968 (if believed), `gross_sales` from 408194.88 (true) to 409374.16 (if believed), `discounts` from 62662.8 (true) to 62973.42 (if believed), `returns` from 32802.48 (true) to 32936.34 (if believed), `net_sales` from 312729.6 (true) to 313464.4 (if believed), `shipping` from 6053.64 (true) to 6051.88 (if believed)
- **cancel_refund** moves `orders` from 964 (true) to 965 (if believed), `gross_sales` from 408194.88 (true) to 408809.03 (if believed), `discounts` from 62662.8 (true) to 62799.2 (if believed), `returns` from 32802.48 (true) to 33280.23 (if believed)
  Orders in this store that carry it (first 8): #5079, #5957, #6786, #7407, #8932, #9711, #11936, #12141
- **kept_refund** moves `returns` from 32802.48 (true) to 33198.86 (if believed), `net_sales` from 312729.6 (true) to 312333.22 (if believed)
  Orders in this store that carry it (first 12): #4285, #4409, #4498, #4502, #4603, #4762, #4776, #5021, #5212, #5580, #5590, #5785
- **return_status** moves `returns` from 32802.48 (true) to 32599.62 (if believed), `net_sales` from 312729.6 (true) to 312932.46 (if believed)
  Orders in this store that carry it (first 12): #4285, #4338, #4409, #4498, #4502, #4603, #4727, #4762, #4776, #5021, #5212, #5580
- **no_feed** moves `orders` from 964 (true) to 926 (if believed), `gross_sales` from 408194.88 (true) to 394568.41 (if believed), `discounts` from 62662.8 (true) to 60455.24 (if believed), `returns` from 32802.48 (true) to 19969.35 (if believed), `net_sales` from 312729.6 (true) to 314143.82 (if believed), `shipping` from 6053.64 (true) to 5784.71 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `orders` from 964 (true) to 1000 (if believed), `gross_sales` from 408194.88 (true) to 415589.59 (if believed), `discounts` from 62662.8 (true) to 70057.51 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782
- **shipping_basis** moves `shipping` from 6053.64 (true) to 6109.18 (if believed)
  Orders in this store that carry it (first 12): #4380, #5040, #5528, #5544, #5725, #7186, #7207, #7266, #7492, #7575, #10664, #11840

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

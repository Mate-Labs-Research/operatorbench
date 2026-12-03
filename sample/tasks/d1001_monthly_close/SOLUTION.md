# Solution note: d1001_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2628
- `gross_sales`: 453276.97
- `discounts`: 39240.66
- `returns`: 8479.76
- `net_sales`: 405556.55
- `shipping`: 6876.66
- `gift_card_sales`: 725.0

## What moves the answer

- **store_time** moves `orders` from 2628 (true) to 2625 (if believed), `gross_sales` from 453276.97 (true) to 452208.49 (if believed), `discounts` from 39240.66 (true) to 39280.86 (if believed), `returns` from 8479.76 (true) to 8604.76 (if believed), `net_sales` from 405556.55 (true) to 404322.87 (if believed), `shipping` from 6876.66 (true) to 6806.93 (if believed), `gift_card_sales` from 725.0 (true) to 675.0 (if believed)
- **cancel_refund** moves `orders` from 2628 (true) to 2630 (if believed), `gross_sales` from 453276.97 (true) to 453895.96 (if believed), `discounts` from 39240.66 (true) to 39278.66 (if believed), `returns` from 8479.76 (true) to 9060.75 (if believed), `shipping` from 6876.66 (true) to 6894.98 (if believed)
  Orders in this store that carry it (first 12): #4884, #6024, #6303, #6826, #9857, #11011, #12377, #12384, #14462, #15548, #15899, #15940
- **return_status** moves `returns` from 8479.76 (true) to 0.0 (if believed), `net_sales` from 405556.55 (true) to 414036.31 (if believed)
  Orders in this store that carry it (first 12): #4177, #4256, #4289, #4436, #4540, #4625, #4804, #4832, #4903, #4925, #4940, #4961
- **paid_status** moves `orders` from 2628 (true) to 2643 (if believed), `gross_sales` from 453276.97 (true) to 455620.95 (if believed), `discounts` from 39240.66 (true) to 41584.64 (if believed)
  Orders in this store that carry it (first 12): #5394, #5898, #6169, #6935, #7000, #7129, #8395, #8697, #8862, #8981, #9263, #9973
- **shipping_basis** moves `shipping` from 6876.66 (true) to 6904.06 (if believed)
  Orders in this store that carry it (first 12): #5669, #6270, #6300, #9011, #9483, #9892, #10651, #13135, #13556, #15167, #15551, #16339

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

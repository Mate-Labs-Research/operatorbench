# Solution note: d1013_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 792
- `gross_sales`: 149658.18
- `discounts`: 15555.49
- `returns`: 7066.49
- `net_sales`: 127036.2
- `shipping`: 3591.15
- `gift_card_sales`: 200.0

## What moves the answer

- **store_time** moves `orders` from 792 (true) to 801 (if believed), `gross_sales` from 149658.18 (true) to 150799.17 (if believed), `discounts` from 15555.49 (true) to 15646.09 (if believed), `returns` from 7066.49 (true) to 7150.24 (if believed), `net_sales` from 127036.2 (true) to 128002.84 (if believed), `shipping` from 3591.15 (true) to 3651.26 (if believed)
- **kept_refund** moves `returns` from 7066.49 (true) to 7360.49 (if believed), `net_sales` from 127036.2 (true) to 126742.2 (if believed)
  Orders in this store that carry it (first 12): #3680, #3685, #3955, #4116, #4120, #4288, #4443, #4465, #4486, #4694, #4814, #4849
- **return_status** moves `returns` from 7066.49 (true) to 7201.49 (if believed), `net_sales` from 127036.2 (true) to 126901.2 (if believed)
  Orders in this store that carry it (first 12): #3680, #3685, #3955, #4116, #4120, #4165, #4280, #4288, #4443, #4465, #4486, #4604
- **no_feed** moves `returns` from 7066.49 (true) to 6922.49 (if believed), `net_sales` from 127036.2 (true) to 127180.2 (if believed)
  Orders in this store that carry it (first 12): #3768, #3992, #4182, #4421, #4553, #4572, #4717, #4751, #4764, #4964, #4973, #5023
- **paid_status** moves `orders` from 792 (true) to 793 (if believed), `gross_sales` from 149658.18 (true) to 149770.18 (if believed), `discounts` from 15555.49 (true) to 15667.49 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1032_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 4618
- `gross_sales`: 536960.08
- `discounts`: 55061.79
- `returns`: 5338.83
- `net_sales`: 476559.46
- `shipping`: 11258.45
- `gift_card_sales`: 1925.0

## What moves the answer

- **imported** moves `orders` from 4618 (true) to 4619 (if believed), `gross_sales` from 536960.08 (true) to 537130.87 (if believed), `net_sales` from 476559.46 (true) to 476730.25 (if believed), `shipping` from 11258.45 (true) to 11283.4 (if believed)
  Orders in this store that carry it (first 12): #2313, #2365, #3073, #3614, #3736, #3809, #3868, #4036, #4159, #4169, #4354, #4603
- **store_time** moves `orders` from 4618 (true) to 4661 (if believed), `gross_sales` from 536960.08 (true) to 542416.37 (if believed), `discounts` from 55061.79 (true) to 55589.09 (if believed), `net_sales` from 476559.46 (true) to 481488.45 (if believed), `shipping` from 11258.45 (true) to 11415.0 (if believed)
- **cancel_refund** moves `orders` from 4618 (true) to 4620 (if believed), `gross_sales` from 536960.08 (true) to 537060.83 (if believed), `discounts` from 55061.79 (true) to 55074.49 (if believed), `returns` from 5338.83 (true) to 5426.88 (if believed)
  Orders in this store that carry it (first 5): #4205, #8291, #11089, #22181, #23980
- **kept_refund** moves `returns` from 5338.83 (true) to 5434.83 (if believed), `net_sales` from 476559.46 (true) to 476463.46 (if believed)
  Orders in this store that carry it (first 12): #3422, #4033, #4194, #5635, #6471, #7109, #7371, #8599, #11285, #12502, #18121, #19095
- **return_status** moves `returns` from 5338.83 (true) to 4437.58 (if believed), `net_sales` from 476559.46 (true) to 477460.71 (if believed)
  Orders in this store that carry it (first 12): #2298, #2464, #2704, #2908, #3008, #3422, #3488, #3573, #3662, #3701, #3704, #4033
- **no_feed** moves `orders` from 4618 (true) to 4615 (if believed), `gross_sales` from 536960.08 (true) to 536693.08 (if believed), `discounts` from 55061.79 (true) to 55031.79 (if believed), `returns` from 5338.83 (true) to 4768.61 (if believed), `net_sales` from 476559.46 (true) to 476892.68 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245
- **shipping_basis** moves `shipping` from 11258.45 (true) to 11316.25 (if believed)
  Orders in this store that carry it (first 10): #10310, #10689, #12874, #14314, #14385, #15922, #21752, #22524, #24713, #25315

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1032_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_outdoor_decor`: 365
- `units_tools`: 744
- `units_planters`: 355
- `units_tool_sets`: 84
- `sales_outdoor_decor`: 26705.07
- `sales_tools`: 23293.51
- `sales_planters`: 22590.77
- `sales_tool_sets`: 9996.0

## What moves the answer

- **set_pieces** moves `units_tool_sets` from 84 (true) to 420 (if believed)
  Orders in this store that carry it (first 12): #2164, #2193, #2203, #2208, #2211, #2212, #2218, #2230, #2249, #2261, #2264, #2273
- **store_time** moves `units_outdoor_decor` from 365 (true) to 367 (if believed), `units_planters` from 355 (true) to 350 (if believed), `units_tools` from 744 (true) to 720 (if believed), `units_tool_sets` from 84 (true) to 78 (if believed), `sales_outdoor_decor` from 26705.07 (true) to 27526.19 (if believed), `sales_planters` from 22590.77 (true) to 22499.15 (if believed), `sales_tools` from 23293.51 (true) to 22425.0 (if believed), `sales_tool_sets` from 9996.0 (true) to 9267.76 (if believed)
- **no_feed** moves `units_outdoor_decor` from 365 (true) to 364 (if believed), `sales_outdoor_decor` from 26705.07 (true) to 26647.47 (if believed)
  Orders in this store that carry it (first 12): #2158, #2166, #2168, #2176, #2177, #2189, #2195, #2214, #2219, #2222, #2228, #2245

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

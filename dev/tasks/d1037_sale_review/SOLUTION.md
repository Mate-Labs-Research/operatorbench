# Solution note: d1037_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_bags`: 808
- `units_backpacks`: 318
- `units_no_product_type`: 349
- `units_apparel`: 166
- `units_accessories`: 206
- `units_travel_kits`: 41
- `sales_bags`: 65307.38
- `sales_backpacks`: 45103.41
- `sales_no_product_type`: 29134.79
- `sales_apparel`: 11287.81
- `sales_accessories`: 5234.99
- `sales_travel_kits`: 2857.31

## What moves the answer

- **set_pieces** moves `units_travel_kits` from 41 (true) to 123 (if believed)
  Orders in this store that carry it (first 12): WS-5275, WS-5317, WS-5357, WS-5372, WS-5375, WS-5432, WS-5459, WS-5475, WS-5482, WS-5517, WS-5519, WS-5536
- **store_time** moves `units_bags` from 808 (true) to 795 (if believed), `units_backpacks` from 318 (true) to 312 (if believed), `units_no_product_type` from 349 (true) to 342 (if believed), `units_apparel` from 166 (true) to 159 (if believed), `units_accessories` from 206 (true) to 205 (if believed), `units_travel_kits` from 41 (true) to 38 (if believed), `sales_bags` from 65307.38 (true) to 63737.51 (if believed), `sales_backpacks` from 45103.41 (true) to 43927.9 (if believed), `sales_no_product_type` from 29134.79 (true) to 28239.43 (if believed), `sales_apparel` from 11287.81 (true) to 10847.86 (if believed), `sales_accessories` from 5234.99 (true) to 5134.79 (if believed), `sales_travel_kits` from 2857.31 (true) to 2623.67 (if believed)
- **no_feed** moves `units_bags` from 808 (true) to 807 (if believed), `sales_bags` from 65307.38 (true) to 65198.79 (if believed)
  Orders in this store that carry it (first 12): WS-5323, WS-5332, WS-5557, WS-5730, WS-5793, WS-5848, WS-5962, WS-5989, WS-6127, WS-6252, WS-6277, WS-6311
- **paid_status** moves `units_bags` from 808 (true) to 815 (if believed), `units_backpacks` from 318 (true) to 319 (if believed), `units_no_product_type` from 349 (true) to 354 (if believed), `units_apparel` from 166 (true) to 168 (if believed), `units_accessories` from 206 (true) to 207 (if believed)
  Orders in this store that carry it (first 12): WS-5860, WS-5905, WS-5971, WS-5981, WS-6231, WS-6383, WS-6436, WS-6600, WS-6624, WS-6840, WS-6842, WS-6848

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

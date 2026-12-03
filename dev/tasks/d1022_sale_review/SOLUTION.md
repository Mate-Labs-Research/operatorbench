# Solution note: d1022_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_notebooks`: 567
- `units_pens`: 277
- `units_accessories`: 179
- `units_planners`: 129
- `sales_notebooks`: 9830.4
- `sales_pens`: 6120.89
- `sales_accessories`: 4320.3
- `sales_planners`: 4016.8

## What moves the answer

- **store_time** moves `units_notebooks` from 567 (true) to 559 (if believed), `units_pens` from 277 (true) to 260 (if believed), `units_accessories` from 179 (true) to 169 (if believed), `sales_notebooks` from 9830.4 (true) to 9723.61 (if believed), `sales_pens` from 6120.89 (true) to 5771.21 (if believed), `sales_accessories` from 4320.3 (true) to 4151.6 (if believed), `sales_planners` from 4016.8 (true) to 3985.42 (if believed)
- **no_feed** moves `units_notebooks` from 567 (true) to 566 (if believed), `sales_notebooks` from 9830.4 (true) to 9811.2 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `units_notebooks` from 567 (true) to 576 (if believed), `units_pens` from 277 (true) to 285 (if believed), `units_accessories` from 179 (true) to 191 (if believed), `units_planners` from 129 (true) to 136 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

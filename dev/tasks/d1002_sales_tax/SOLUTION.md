# Solution note: d1002_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 2634.73
- `sales_tax_tx`: 2307.91
- `sales_tax_ny`: 898.17
- `sales_tax_pa`: 777.16
- `sales_tax_oh`: 353.35
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 6971.32

## What moves the answer

- **store_time** moves `sales_tax_ca` from 2634.73 (true) to 2611.9 (if believed), `sales_tax_tx` from 2307.91 (true) to 2305.83 (if believed), `sales_tax_ny` from 898.17 (true) to 903.53 (if believed), `sales_tax_pa` from 777.16 (true) to 765.85 (if believed), `sales_tax_oh` from 353.35 (true) to 346.27 (if believed), `sales_tax_total` from 6971.32 (true) to 6933.38 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

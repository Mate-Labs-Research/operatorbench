# Solution note: d1040_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 666.46
- `sales_tax_tx`: 644.19
- `sales_tax_fl`: 358.4
- `sales_tax_ny`: 322.72
- `sales_tax_pa`: 166.65
- `sales_tax_nj`: 107.98
- `sales_tax_nc`: 90.86
- `sales_tax_mn`: 77.35
- `sales_tax_other_states`: 167.09
- `sales_tax_total`: 2601.7

## What moves the answer

- **store_time** moves `sales_tax_ca` from 666.46 (true) to 667.97 (if believed), `sales_tax_tx` from 644.19 (true) to 640.67 (if believed), `sales_tax_total` from 2601.7 (true) to 2599.69 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

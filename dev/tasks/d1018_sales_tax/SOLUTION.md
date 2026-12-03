# Solution note: d1018_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 5130.18
- `sales_tax_tx`: 1907.46
- `sales_tax_il`: 1437.53
- `sales_tax_pa`: 1337.04
- `sales_tax_ny`: 1322.86
- `sales_tax_fl`: 1315.83
- `sales_tax_az`: 1118.52
- `sales_tax_oh`: 967.87
- `sales_tax_other_states`: 9059.45
- `sales_tax_total`: 23596.74

## What moves the answer

- **store_time** moves `sales_tax_ca` from 5130.18 (true) to 5121.79 (if believed), `sales_tax_il` from 1437.53 (true) to 1481.76 (if believed), `sales_tax_fl` from 1315.83 (true) to 1334.37 (if believed), `sales_tax_other_states` from 9059.45 (true) to 9019.37 (if believed), `sales_tax_total` from 23596.74 (true) to 23611.04 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

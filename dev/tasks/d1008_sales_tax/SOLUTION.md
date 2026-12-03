# Solution note: d1008_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_tx`: 6750.5
- `sales_tax_ny`: 3826.29
- `sales_tax_fl`: 2093.83
- `sales_tax_pa`: 1634.23
- `sales_tax_nc`: 1501.96
- `sales_tax_il`: 1460.5
- `sales_tax_ma`: 1109.04
- `sales_tax_md`: 886.37
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 19262.72

## What moves the answer

- **imported** moves `sales_tax_tx` from 6750.5 (true) to 6722.9 (if believed), `sales_tax_pa` from 1634.23 (true) to 1642.12 (if believed), `sales_tax_nc` from 1501.96 (true) to 1497.02 (if believed), `sales_tax_ma` from 1109.04 (true) to 1086.93 (if believed), `sales_tax_total` from 19262.72 (true) to 19215.96 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `sales_tax_tx` from 6750.5 (true) to 6646.66 (if believed), `sales_tax_ny` from 3826.29 (true) to 3780.92 (if believed), `sales_tax_fl` from 2093.83 (true) to 2022.48 (if believed), `sales_tax_pa` from 1634.23 (true) to 1627.63 (if believed), `sales_tax_il` from 1460.5 (true) to 1452.58 (if believed), `sales_tax_nc` from 1501.96 (true) to 1441.34 (if believed), `sales_tax_ma` from 1109.04 (true) to 1093.06 (if believed), `sales_tax_md` from 886.37 (true) to 861.48 (if believed), `sales_tax_total` from 19262.72 (true) to 18926.15 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1003_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 5014.09
- `sales_tax_ca`: 4250.05
- `sales_tax_ny`: 2454.7
- `sales_tax_oh`: 2373.25
- `sales_tax_il`: 2004.62
- `sales_tax_nc`: 1663.86
- `sales_tax_pa`: 1418.61
- `sales_tax_mi`: 1315.97
- `sales_tax_nj`: 1099.55
- `sales_tax_co`: 1025.01
- `sales_tax_other_states`: 6262.92
- `sales_tax_total`: 28882.63

## What moves the answer

- **store_time** moves `sales_tax_tx` from 5014.09 (true) to 5014.28 (if believed), `sales_tax_ca` from 4250.05 (true) to 4252.2 (if believed), `sales_tax_ny` from 2454.7 (true) to 2458.91 (if believed), `sales_tax_il` from 2004.62 (true) to 2015.12 (if believed), `sales_tax_nc` from 1663.86 (true) to 1666.66 (if believed), `sales_tax_mi` from 1315.97 (true) to 1297.08 (if believed), `sales_tax_co` from 1025.01 (true) to 1038.14 (if believed), `sales_tax_other_states` from 6262.92 (true) to 6265.43 (if believed), `sales_tax_total` from 28882.63 (true) to 28899.23 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

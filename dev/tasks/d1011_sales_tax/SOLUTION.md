# Solution note: d1011_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 4392.32
- `sales_tax_tx`: 2410.54
- `sales_tax_ny`: 1957.4
- `sales_tax_fl`: 1460.15
- `sales_tax_nj`: 1018.17
- `sales_tax_nc`: 970.07
- `sales_tax_ga`: 903.88
- `sales_tax_pa`: 871.8
- `sales_tax_mn`: 833.25
- `sales_tax_va`: 679.74
- `sales_tax_other_states`: 2060.68
- `sales_tax_total`: 17558.0

## What moves the answer

- **imported** moves `sales_tax_ca` from 4392.32 (true) to 4387.4 (if believed), `sales_tax_total` from 17558.0 (true) to 17553.08 (if believed)
  Orders in this store that carry it (first 12): #2593, #5867, #6112, #6963, #7551, #7579, #8638, #9751, #11858, #12828, #14581, #14847
- **store_time** moves `sales_tax_ca` from 4392.32 (true) to 4408.49 (if believed), `sales_tax_tx` from 2410.54 (true) to 2377.93 (if believed), `sales_tax_ny` from 1957.4 (true) to 1951.92 (if believed), `sales_tax_fl` from 1460.15 (true) to 1447.3 (if believed), `sales_tax_nj` from 1018.17 (true) to 1012.28 (if believed), `sales_tax_nc` from 970.07 (true) to 949.05 (if believed), `sales_tax_ga` from 903.88 (true) to 903.2 (if believed), `sales_tax_pa` from 871.8 (true) to 880.09 (if believed), `sales_tax_mn` from 833.25 (true) to 828.36 (if believed), `sales_tax_va` from 679.74 (true) to 681.18 (if believed), `sales_tax_other_states` from 2060.68 (true) to 2058.19 (if believed), `sales_tax_total` from 17558.0 (true) to 17497.99 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

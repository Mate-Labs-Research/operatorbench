# Solution note: d1019_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 611.0
- `sales_tax_fl`: 352.51
- `sales_tax_tx`: 309.77
- `sales_tax_ny`: 236.04
- `sales_tax_az`: 232.9
- `sales_tax_mo`: 210.01
- `sales_tax_pa`: 179.81
- `sales_tax_tn`: 162.95
- `sales_tax_sc`: 127.56
- `sales_tax_wi`: 124.95
- `sales_tax_other_states`: 1062.75
- `sales_tax_total`: 3610.25

## What moves the answer

- **swap** moves `sales_tax_fl` from 352.51 (true) to 346.79 (if believed), `sales_tax_other_states` from 1062.75 (true) to 1053.23 (if believed), `sales_tax_total` from 3610.25 (true) to 3595.01 (if believed)
  Orders in this store that carry it (first 9): #2113, #2138, #2428, #2780, #2856, #3271, #3514, #3530, #3813
- **store_time** moves `sales_tax_ca` from 611.0 (true) to 596.52 (if believed), `sales_tax_tx` from 309.77 (true) to 301.15 (if believed), `sales_tax_mo` from 210.01 (true) to 206.09 (if believed), `sales_tax_other_states` from 1062.75 (true) to 1033.52 (if believed), `sales_tax_total` from 3610.25 (true) to 3553.8 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

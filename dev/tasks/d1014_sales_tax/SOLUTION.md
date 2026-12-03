# Solution note: d1014_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 5852.83
- `sales_tax_ca`: 4137.75
- `sales_tax_il`: 2421.13
- `sales_tax_oh`: 2331.89
- `sales_tax_fl`: 2008.8
- `sales_tax_pa`: 1786.64
- `sales_tax_nc`: 1652.8
- `sales_tax_tn`: 1519.93
- `sales_tax_other_states`: 13100.58
- `sales_tax_total`: 34812.35

## What moves the answer

- **swap** moves `sales_tax_tx` from 5852.83 (true) to 5840.62 (if believed), `sales_tax_il` from 2421.13 (true) to 2408.56 (if believed), `sales_tax_nc` from 1652.8 (true) to 1644.29 (if believed), `sales_tax_total` from 34812.35 (true) to 34779.06 (if believed)
  Orders in this store that carry it (first 12): #1470, #2136, #2918, #3034, #3678, #3805, #3989, #4186, #4395, #4603, #5088, #5258
- **store_time** moves `sales_tax_tx` from 5852.83 (true) to 5872.2 (if believed), `sales_tax_ca` from 4137.75 (true) to 4119.55 (if believed), `sales_tax_il` from 2421.13 (true) to 2432.56 (if believed), `sales_tax_oh` from 2331.89 (true) to 2299.42 (if believed), `sales_tax_fl` from 2008.8 (true) to 1998.54 (if believed), `sales_tax_pa` from 1786.64 (true) to 1771.66 (if believed), `sales_tax_nc` from 1652.8 (true) to 1643.53 (if believed), `sales_tax_tn` from 1519.93 (true) to 1516.84 (if believed), `sales_tax_other_states` from 13100.58 (true) to 13083.7 (if believed), `sales_tax_total` from 34812.35 (true) to 34738.0 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

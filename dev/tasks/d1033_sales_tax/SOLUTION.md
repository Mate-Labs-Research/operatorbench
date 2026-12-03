# Solution note: d1033_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_tx`: 6458.02
- `sales_tax_ca`: 5149.32
- `sales_tax_fl`: 4072.27
- `sales_tax_pa`: 1925.43
- `sales_tax_il`: 1813.83
- `sales_tax_nc`: 1732.53
- `sales_tax_ga`: 1291.16
- `sales_tax_mi`: 974.65
- `sales_tax_other_states`: 6269.45
- `sales_tax_total`: 29686.66

Also accepted, as a whole (second defensible reading 'lenient'): `sales_tax_il` = 1823.77, `sales_tax_total` = 29696.6

## What moves the answer

- **swap** moves `sales_tax_tx` from 6458.02 (true) to 6453.86 (if believed), `sales_tax_fl` from 4072.27 (true) to 4061.41 (if believed), `sales_tax_il` from 1813.83 (true) to 1812.18 (if believed), `sales_tax_nc` from 1732.53 (true) to 1727.87 (if believed), `sales_tax_ga` from 1291.16 (true) to 1284.14 (if believed), `sales_tax_other_states` from 6269.45 (true) to 6237.6 (if believed), `sales_tax_total` from 29686.66 (true) to 29626.46 (if believed)
  Orders in this store that carry it (first 12): #SC5129, #SC5548, #SC5631, #SC6082, #SC6300, #SC6620, #SC7202, #SC7679, #SC7864, #SC7967, #SC8502, #SC8523
- **addon** moves `sales_tax_il` from 1813.83 (true) to 1823.77 (if believed), `sales_tax_total` from 29686.66 (true) to 29696.6 (if believed)
  Orders in this store that carry it (first 4): #SC13561, #SC20781, #SC22697, #SC25007
- **store_time** moves `sales_tax_tx` from 6458.02 (true) to 6458.86 (if believed), `sales_tax_ca` from 5149.32 (true) to 5136.1 (if believed), `sales_tax_fl` from 4072.27 (true) to 4099.41 (if believed), `sales_tax_il` from 1813.83 (true) to 1817.1 (if believed), `sales_tax_other_states` from 6269.45 (true) to 6242.38 (if believed), `sales_tax_total` from 29686.66 (true) to 29677.62 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1027_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 1845.03
- `sales_tax_tx`: 1042.67
- `sales_tax_fl`: 831.8
- `sales_tax_ny`: 663.77
- `sales_tax_oh`: 494.35
- `sales_tax_il`: 400.14
- `sales_tax_va`: 299.02
- `sales_tax_ga`: 233.79
- `sales_tax_other_states`: 236.31
- `sales_tax_total`: 6046.88

## What moves the answer

- **swap** moves `sales_tax_ca` from 1845.03 (true) to 1811.51 (if believed), `sales_tax_ny` from 663.77 (true) to 656.37 (if believed), `sales_tax_oh` from 494.35 (true) to 482.8 (if believed), `sales_tax_il` from 400.14 (true) to 396.42 (if believed), `sales_tax_va` from 299.02 (true) to 292.76 (if believed), `sales_tax_other_states` from 236.31 (true) to 234.28 (if believed), `sales_tax_total` from 6046.88 (true) to 5982.4 (if believed)
  Orders in this store that carry it (first 12): #1225, #1498, #1600, #1702, #1825, #1830, #2108, #2136, #2162, #2189, #2249, #2349
- **store_time** moves `sales_tax_ca` from 1845.03 (true) to 1828.03 (if believed), `sales_tax_tx` from 1042.67 (true) to 1025.6 (if believed), `sales_tax_fl` from 831.8 (true) to 828.51 (if believed), `sales_tax_il` from 400.14 (true) to 402.61 (if believed), `sales_tax_other_states` from 236.31 (true) to 263.73 (if believed), `sales_tax_total` from 6046.88 (true) to 6039.41 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

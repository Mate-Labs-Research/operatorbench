# Solution note: d1006_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 3867.21
- `sales_tax_tx`: 1989.84
- `sales_tax_ny`: 1512.89
- `sales_tax_fl`: 1190.3
- `sales_tax_pa`: 1018.54
- `sales_tax_oh`: 929.01
- `sales_tax_wa`: 680.36
- `sales_tax_in`: 677.95
- `sales_tax_other_states`: 4405.57
- `sales_tax_total`: 16271.67

## What moves the answer

- **swap** moves `sales_tax_fl` from 1190.3 (true) to 1186.69 (if believed), `sales_tax_total` from 16271.67 (true) to 16268.06 (if believed)
  Orders in this store that carry it (first 12): #6592, #6967, #7199, #7293, #7631, #7960, #8232, #8508, #9033, #9616, #9710, #9966
- **store_time** moves `sales_tax_ca` from 3867.21 (true) to 3824.63 (if believed), `sales_tax_tx` from 1989.84 (true) to 1966.21 (if believed), `sales_tax_ny` from 1512.89 (true) to 1497.93 (if believed), `sales_tax_fl` from 1190.3 (true) to 1108.01 (if believed), `sales_tax_pa` from 1018.54 (true) to 996.7 (if believed), `sales_tax_oh` from 929.01 (true) to 939.56 (if believed), `sales_tax_wa` from 680.36 (true) to 674.99 (if believed), `sales_tax_in` from 677.95 (true) to 667.88 (if believed), `sales_tax_other_states` from 4405.57 (true) to 4364.14 (if believed), `sales_tax_total` from 16271.67 (true) to 16040.05 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

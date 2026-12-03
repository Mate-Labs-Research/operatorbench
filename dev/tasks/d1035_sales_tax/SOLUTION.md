# Solution note: d1035_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 24491.64
- `sales_tax_tx`: 20980.81
- `sales_tax_ny`: 15487.22
- `sales_tax_fl`: 12826.1
- `sales_tax_il`: 12140.94
- `sales_tax_oh`: 10189.39
- `sales_tax_other_states`: 57439.89
- `sales_tax_total`: 153555.99

## What moves the answer

- **store_time** moves `sales_tax_ca` from 24491.64 (true) to 24405.56 (if believed), `sales_tax_tx` from 20980.81 (true) to 20836.06 (if believed), `sales_tax_ny` from 15487.22 (true) to 15427.02 (if believed), `sales_tax_fl` from 12826.1 (true) to 13011.87 (if believed), `sales_tax_il` from 12140.94 (true) to 12156.81 (if believed), `sales_tax_other_states` from 57439.89 (true) to 57842.18 (if believed), `sales_tax_total` from 153555.99 (true) to 153868.89 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

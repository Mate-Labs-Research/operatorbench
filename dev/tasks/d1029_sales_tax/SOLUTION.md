# Solution note: d1029_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_fl`: 1912.61
- `sales_tax_pa`: 1309.77
- `sales_tax_il`: 1133.05
- `sales_tax_mi`: 874.87
- `sales_tax_va`: 651.49
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 5881.79

## What moves the answer

- **store_time** moves `sales_tax_fl` from 1912.61 (true) to 1890.87 (if believed), `sales_tax_pa` from 1309.77 (true) to 1320.75 (if believed), `sales_tax_il` from 1133.05 (true) to 1132.84 (if believed), `sales_tax_mi` from 874.87 (true) to 869.23 (if believed), `sales_tax_total` from 5881.79 (true) to 5865.18 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

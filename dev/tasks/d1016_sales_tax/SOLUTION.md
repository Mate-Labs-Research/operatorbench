# Solution note: d1016_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 9554.13
- `sales_tax_fl`: 3545.8
- `sales_tax_mi`: 1136.37
- `sales_tax_az`: 1038.88
- `sales_tax_mn`: 799.23
- `sales_tax_al`: 614.14
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 16688.55

## What moves the answer

- **store_time** moves `sales_tax_ca` from 9554.13 (true) to 9824.06 (if believed), `sales_tax_fl` from 3545.8 (true) to 3542.08 (if believed), `sales_tax_mi` from 1136.37 (true) to 1140.02 (if believed), `sales_tax_mn` from 799.23 (true) to 786.9 (if believed), `sales_tax_al` from 614.14 (true) to 630.28 (if believed), `sales_tax_total` from 16688.55 (true) to 16962.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

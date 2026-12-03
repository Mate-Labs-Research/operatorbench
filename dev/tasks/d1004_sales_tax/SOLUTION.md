# Solution note: d1004_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 1079.64
- `sales_tax_il`: 572.9
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 1652.54

## What moves the answer

- **failed_refund** moves `sales_tax_ca` from 1079.64 (true) to 1079.04 (if believed), `sales_tax_total` from 1652.54 (true) to 1651.94 (if believed)
- **store_time** moves `sales_tax_ca` from 1079.64 (true) to 1081.69 (if believed), `sales_tax_il` from 572.9 (true) to 577.26 (if believed), `sales_tax_total` from 1652.54 (true) to 1658.95 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

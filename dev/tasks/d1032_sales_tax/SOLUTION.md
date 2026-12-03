# Solution note: d1032_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 7668.15
- `sales_tax_md`: 997.39
- `sales_tax_mo`: 873.77
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 9539.31

## What moves the answer

- **store_time** moves `sales_tax_ca` from 7668.15 (true) to 7652.35 (if believed), `sales_tax_md` from 997.39 (true) to 992.94 (if believed), `sales_tax_mo` from 873.77 (true) to 877.67 (if believed), `sales_tax_total` from 9539.31 (true) to 9522.96 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

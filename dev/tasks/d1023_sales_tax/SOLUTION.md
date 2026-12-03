# Solution note: d1023_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 7604.05
- `sales_tax_co`: 687.53
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 8291.58

## What moves the answer

- **store_time** moves `sales_tax_ca` from 7604.05 (true) to 7624.47 (if believed), `sales_tax_total` from 8291.58 (true) to 8312.0 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

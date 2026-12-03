# Solution note: d1013_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 4012.65
- `sales_tax_tx`: 3188.87
- `sales_tax_fl`: 1640.79
- `sales_tax_ny`: 1344.66
- `sales_tax_pa`: 1130.02
- `sales_tax_il`: 802.14
- `sales_tax_mi`: 627.53
- `sales_tax_mn`: 611.4
- `sales_tax_oh`: 557.0
- `sales_tax_wi`: 550.1
- `sales_tax_other_states`: 6915.43
- `sales_tax_total`: 21380.59

## What moves the answer

- **store_time** moves `sales_tax_ca` from 4012.65 (true) to 3991.41 (if believed), `sales_tax_fl` from 1640.79 (true) to 1661.96 (if believed), `sales_tax_ny` from 1344.66 (true) to 1338.94 (if believed), `sales_tax_oh` from 557.0 (true) to 592.88 (if believed), `sales_tax_mn` from 611.4 (true) to 591.59 (if believed), `sales_tax_wi` from 550.1 (true) to 531.28 (if believed), `sales_tax_other_states` from 6915.43 (true) to 6960.42 (if believed), `sales_tax_total` from 21380.59 (true) to 21417.04 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

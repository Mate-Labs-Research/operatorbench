# Solution note: d1009_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 3402.23
- `sales_tax_ga`: 1115.23
- `sales_tax_nj`: 1081.5
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 5598.96

Also accepted, as a whole (second defensible reading 'lenient'): `sales_tax_tx` = 3408.75, `sales_tax_total` = 5605.48

## What moves the answer

- **addon** moves `sales_tax_tx` from 3402.23 (true) to 3410.47 (if believed), `sales_tax_nj` from 1081.5 (true) to 1090.68 (if believed), `sales_tax_total` from 5598.96 (true) to 5616.38 (if believed)
  Orders in this store that carry it (first 12): CG9295-D2C, CG9951-D2C, CG10661-D2C, CG10738-D2C, CG10922-D2C, CG11066-D2C, CG11819-D2C, CG13220-D2C, CG15183-D2C, CG16136-D2C, CG16153-D2C, CG16469-D2C
- **store_time** moves `sales_tax_tx` from 3402.23 (true) to 3415.08 (if believed), `sales_tax_ga` from 1115.23 (true) to 1104.17 (if believed), `sales_tax_nj` from 1081.5 (true) to 1070.93 (if believed), `sales_tax_total` from 5598.96 (true) to 5590.18 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

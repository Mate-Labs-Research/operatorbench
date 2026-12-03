# Solution note: d1024_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 1672.01
- `sales_tax_wa`: 632.4
- `sales_tax_oh`: 585.22
- `sales_tax_tn`: 394.76
- `sales_tax_in`: 381.1
- `sales_tax_va`: 343.66
- `sales_tax_md`: 321.54
- `sales_tax_mi`: 301.84
- `sales_tax_other_states`: 129.32
- `sales_tax_total`: 4761.85

Also accepted, as a whole (second defensible reading 'lenient'): `sales_tax_ca` = 1697.24, `sales_tax_total` = 4787.08

## What moves the answer

- **swap** moves `sales_tax_tn` from 394.76 (true) to 391.72 (if believed), `sales_tax_in` from 381.1 (true) to 380.26 (if believed), `sales_tax_va` from 343.66 (true) to 340.84 (if believed), `sales_tax_total` from 4761.85 (true) to 4755.15 (if believed)
  Orders in this store that carry it (first 12): #4286, #4472, #4493, #4502, #4575, #4939, #5011, #5217, #5434, #5546, #5555, #5563
- **addon** moves `sales_tax_ca` from 1672.01 (true) to 1697.24 (if believed), `sales_tax_total` from 4761.85 (true) to 4787.08 (if believed)
  Orders in this store that carry it (first 3): #5986, #8092, #11323
- **store_time** moves `sales_tax_ca` from 1672.01 (true) to 1663.22 (if believed), `sales_tax_oh` from 585.22 (true) to 577.73 (if believed), `sales_tax_tn` from 394.76 (true) to 402.02 (if believed), `sales_tax_va` from 343.66 (true) to 337.29 (if believed), `sales_tax_total` from 4761.85 (true) to 4746.46 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

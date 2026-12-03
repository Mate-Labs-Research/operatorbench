# Solution note: d1036_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 9544.19
- `sales_tax_tx`: 5573.43
- `sales_tax_fl`: 5029.29
- `sales_tax_il`: 4105.13
- `sales_tax_wa`: 3021.92
- `sales_tax_oh`: 2526.86
- `sales_tax_ny`: 2517.13
- `sales_tax_pa`: 2458.84
- `sales_tax_mi`: 2405.63
- `sales_tax_mo`: 1918.75
- `sales_tax_other_states`: 14984.08
- `sales_tax_total`: 54085.25

Also accepted, as a whole (second defensible reading 'lenient'): `sales_tax_ca` = 9555.03, `sales_tax_total` = 54096.09

## What moves the answer

- **swap** moves `sales_tax_ca` from 9544.19 (true) to 9521.74 (if believed), `sales_tax_tx` from 5573.43 (true) to 5570.08 (if believed), `sales_tax_fl` from 5029.29 (true) to 5019.14 (if believed), `sales_tax_il` from 4105.13 (true) to 4090.23 (if believed), `sales_tax_ny` from 2517.13 (true) to 2499.29 (if believed), `sales_tax_oh` from 2526.86 (true) to 2499.11 (if believed), `sales_tax_pa` from 2458.84 (true) to 2449.15 (if believed), `sales_tax_mi` from 2405.63 (true) to 2392.57 (if believed), `sales_tax_other_states` from 14984.08 (true) to 14944.95 (if believed), `sales_tax_total` from 54085.25 (true) to 53926.93 (if believed)
  Orders in this store that carry it (first 12): CC3337, CC3378, CC3455, CC3595, CC4362, CC4516, CC5037, CC5153, CC5161, CC5347, CC6210, CC6319
- **addon** moves `sales_tax_ca` from 9544.19 (true) to 9555.03 (if believed), `sales_tax_total` from 54085.25 (true) to 54096.09 (if believed)
  Orders in this store that carry it (first 12): CC5364, CC9438, CC10044, CC16016, CC21620, CC25896, CC26040, CC26282, CC26337, CC26371, CC26372, CC26442
- **store_time** moves `sales_tax_ca` from 9544.19 (true) to 9521.09 (if believed), `sales_tax_tx` from 5573.43 (true) to 5563.99 (if believed), `sales_tax_fl` from 5029.29 (true) to 5027.92 (if believed), `sales_tax_il` from 4105.13 (true) to 4118.32 (if believed), `sales_tax_wa` from 3021.92 (true) to 3011.05 (if believed), `sales_tax_oh` from 2526.86 (true) to 2540.74 (if believed), `sales_tax_pa` from 2458.84 (true) to 2455.84 (if believed), `sales_tax_mi` from 2405.63 (true) to 2378.99 (if believed), `sales_tax_mo` from 1918.75 (true) to 1938.63 (if believed), `sales_tax_other_states` from 14984.08 (true) to 14935.35 (if believed), `sales_tax_total` from 54085.25 (true) to 54009.05 (if believed)
- **test_flag** moves `sales_tax_fl` from 5029.29 (true) to 5029.68 (if believed), `sales_tax_oh` from 2526.86 (true) to 2546.38 (if believed), `sales_tax_total` from 54085.25 (true) to 54105.16 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4454, CC5401, CC5552, CC5631, CC5912, CC5993, CC6242, CC6616, CC6641, CC7663

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

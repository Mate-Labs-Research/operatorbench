# Solution note: d1005_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 12643.91
- `sales_tax_fl`: 5950.98
- `sales_tax_tx`: 5699.4
- `sales_tax_ny`: 3508.45
- `sales_tax_il`: 3335.65
- `sales_tax_nj`: 2579.69
- `sales_tax_az`: 2278.22
- `sales_tax_pa`: 2243.14
- `sales_tax_nc`: 2241.81
- `sales_tax_va`: 2190.79
- `sales_tax_other_states`: 19910.54
- `sales_tax_total`: 62582.58

## What moves the answer

- **swap** moves `sales_tax_ca` from 12643.91 (true) to 12622.23 (if believed), `sales_tax_fl` from 5950.98 (true) to 5942.78 (if believed), `sales_tax_tx` from 5699.4 (true) to 5680.12 (if believed), `sales_tax_ny` from 3508.45 (true) to 3505.06 (if believed), `sales_tax_nj` from 2579.69 (true) to 2575.02 (if believed), `sales_tax_az` from 2278.22 (true) to 2261.61 (if believed), `sales_tax_pa` from 2243.14 (true) to 2239.12 (if believed), `sales_tax_other_states` from 19910.54 (true) to 19880.8 (if believed), `sales_tax_total` from 62582.58 (true) to 62474.99 (if believed)
  Orders in this store that carry it (first 12): #4497, #5321, #5323, #5471, #5867, #5944, #6646, #6933, #7253, #7352, #7396, #7682
- **addon** moves `sales_tax_ca` from 12643.91 (true) to 12658.21 (if believed), `sales_tax_fl` from 5950.98 (true) to 5953.79 (if believed), `sales_tax_tx` from 5699.4 (true) to 5710.54 (if believed), `sales_tax_ny` from 3508.45 (true) to 3515.47 (if believed), `sales_tax_il` from 3335.65 (true) to 3340.87 (if believed), `sales_tax_az` from 2278.22 (true) to 2283.58 (if believed), `sales_tax_nc` from 2241.81 (true) to 2244.76 (if believed), `sales_tax_other_states` from 19910.54 (true) to 19923.98 (if believed), `sales_tax_total` from 62582.58 (true) to 62644.82 (if believed)
  Orders in this store that carry it (first 12): #5384, #5904, #5987, #6022, #6412, #7101, #7609, #7852, #7909, #8389, #8955, #9470
- **store_time** moves `sales_tax_ca` from 12643.91 (true) to 12678.33 (if believed), `sales_tax_fl` from 5950.98 (true) to 5942.4 (if believed), `sales_tax_tx` from 5699.4 (true) to 5677.48 (if believed), `sales_tax_ny` from 3508.45 (true) to 3486.97 (if believed), `sales_tax_il` from 3335.65 (true) to 3389.62 (if believed), `sales_tax_nj` from 2579.69 (true) to 2600.92 (if believed), `sales_tax_az` from 2278.22 (true) to 2291.87 (if believed), `sales_tax_nc` from 2241.81 (true) to 2242.52 (if believed), `sales_tax_pa` from 2243.14 (true) to 2237.69 (if believed), `sales_tax_va` from 2190.79 (true) to 2183.35 (if believed), `sales_tax_other_states` from 19910.54 (true) to 19828.63 (if believed), `sales_tax_total` from 62582.58 (true) to 62559.78 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

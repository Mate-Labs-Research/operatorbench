# Solution note: d1034_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 9498.15
- `sales_tax_tx`: 7689.96
- `sales_tax_ny`: 2707.82
- `sales_tax_fl`: 2651.62
- `sales_tax_pa`: 2373.97
- `sales_tax_il`: 1825.73
- `sales_tax_nj`: 1701.63
- `sales_tax_nc`: 1677.66
- `sales_tax_ga`: 1506.86
- `sales_tax_oh`: 1426.48
- `sales_tax_other_states`: 16421.4
- `sales_tax_total`: 49481.28

## What moves the answer

- **addon** moves `sales_tax_ca` from 9498.15 (true) to 9501.28 (if believed), `sales_tax_ny` from 2707.82 (true) to 2713.96 (if believed), `sales_tax_nj` from 1701.63 (true) to 1704.44 (if believed), `sales_tax_other_states` from 16421.4 (true) to 16440.34 (if believed), `sales_tax_total` from 49481.28 (true) to 49512.3 (if believed)
  Orders in this store that carry it (first 12): #7383, #7523, #7845, #8121, #8430, #8805, #9649, #10182, #10197, #12796, #13215, #13300
- **store_time** moves `sales_tax_ca` from 9498.15 (true) to 9354.09 (if believed), `sales_tax_tx` from 7689.96 (true) to 7668.58 (if believed), `sales_tax_ny` from 2707.82 (true) to 2721.26 (if believed), `sales_tax_fl` from 2651.62 (true) to 2645.71 (if believed), `sales_tax_pa` from 2373.97 (true) to 2374.22 (if believed), `sales_tax_il` from 1825.73 (true) to 1826.43 (if believed), `sales_tax_nc` from 1677.66 (true) to 1689.55 (if believed), `sales_tax_nj` from 1701.63 (true) to 1673.84 (if believed), `sales_tax_ga` from 1506.86 (true) to 1518.11 (if believed), `sales_tax_oh` from 1426.48 (true) to 1426.11 (if believed), `sales_tax_other_states` from 16421.4 (true) to 16324.51 (if believed), `sales_tax_total` from 49481.28 (true) to 49222.41 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

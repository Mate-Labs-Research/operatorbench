# Solution note: d1010_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 3155.81
- `sales_tax_tx`: 2131.55
- `sales_tax_fl`: 1395.46
- `sales_tax_oh`: 1025.46
- `sales_tax_nc`: 866.38
- `sales_tax_az`: 842.5
- `sales_tax_il`: 836.79
- `sales_tax_ny`: 730.03
- `sales_tax_other_states`: 10318.77
- `sales_tax_total`: 21302.75

## What moves the answer

- **swap** moves `sales_tax_ca` from 3155.81 (true) to 3153.8 (if believed), `sales_tax_nc` from 866.38 (true) to 862.05 (if believed), `sales_tax_other_states` from 10318.77 (true) to 10315.54 (if believed), `sales_tax_total` from 21302.75 (true) to 21293.18 (if believed)
  Orders in this store that carry it (first 12): JUN4429, JUN4467, JUN4479, JUN4482, JUN4494, JUN4655, JUN4674, JUN4701, JUN4804, JUN4849, JUN4934, JUN5088
- **store_time** moves `sales_tax_ca` from 3155.81 (true) to 3102.02 (if believed), `sales_tax_tx` from 2131.55 (true) to 2049.86 (if believed), `sales_tax_fl` from 1395.46 (true) to 1382.83 (if believed), `sales_tax_oh` from 1025.46 (true) to 974.21 (if believed), `sales_tax_nc` from 866.38 (true) to 834.56 (if believed), `sales_tax_il` from 836.79 (true) to 806.96 (if believed), `sales_tax_az` from 842.5 (true) to 803.31 (if believed), `sales_tax_ny` from 730.03 (true) to 718.67 (if believed), `sales_tax_other_states` from 10318.77 (true) to 10137.58 (if believed), `sales_tax_total` from 21302.75 (true) to 20810.0 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

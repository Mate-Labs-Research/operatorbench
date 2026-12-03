# Solution note: d1017_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_ca`: 19322.58
- `sales_tax_tx`: 12949.88
- `sales_tax_fl`: 7709.41
- `sales_tax_ny`: 6841.84
- `sales_tax_nj`: 5350.31
- `sales_tax_il`: 5166.72
- `sales_tax_oh`: 5048.77
- `sales_tax_pa`: 4994.32
- `sales_tax_az`: 4685.27
- `sales_tax_tn`: 4479.85
- `sales_tax_other_states`: 42543.36
- `sales_tax_total`: 119092.31

## What moves the answer

- **failed_refund** moves `sales_tax_ca` from 19322.58 (true) to 19194.16 (if believed), `sales_tax_nj` from 5350.31 (true) to 5305.94 (if believed), `sales_tax_total` from 119092.31 (true) to 118919.52 (if believed)
  Orders in this store that carry it (first 12): AC-3875, AC-4091, AC-5819, AC-7225, AC-10038, AC-11239, AC-12785, AC-15706, AC-15714, AC-16216, AC-17839, AC-19553
- **swap** moves `sales_tax_ca` from 19322.58 (true) to 18991.9 (if believed), `sales_tax_tx` from 12949.88 (true) to 12912.74 (if believed), `sales_tax_fl` from 7709.41 (true) to 7523.69 (if believed), `sales_tax_ny` from 6841.84 (true) to 6731.28 (if believed), `sales_tax_nj` from 5350.31 (true) to 5274.27 (if believed), `sales_tax_il` from 5166.72 (true) to 5091.41 (if believed), `sales_tax_oh` from 5048.77 (true) to 5003.93 (if believed), `sales_tax_pa` from 4994.32 (true) to 4908.65 (if believed), `sales_tax_az` from 4685.27 (true) to 4642.74 (if believed), `sales_tax_tn` from 4479.85 (true) to 4399.08 (if believed), `sales_tax_other_states` from 42543.36 (true) to 41906.77 (if believed), `sales_tax_total` from 119092.31 (true) to 117386.46 (if believed)
  Orders in this store that carry it (first 12): AC-3886, AC-3899, AC-3923, AC-3953, AC-3989, AC-4060, AC-4068, AC-4127, AC-4143, AC-4211, AC-4217, AC-4246
- **store_time** moves `sales_tax_ca` from 19322.58 (true) to 19359.02 (if believed), `sales_tax_tx` from 12949.88 (true) to 12870.03 (if believed), `sales_tax_fl` from 7709.41 (true) to 7654.25 (if believed), `sales_tax_ny` from 6841.84 (true) to 6583.97 (if believed), `sales_tax_nj` from 5350.31 (true) to 5187.73 (if believed), `sales_tax_pa` from 4994.32 (true) to 5088.93 (if believed), `sales_tax_oh` from 5048.77 (true) to 5086.78 (if believed), `sales_tax_il` from 5166.72 (true) to 5049.34 (if believed), `sales_tax_az` from 4685.27 (true) to 4598.84 (if believed), `sales_tax_other_states` from 42543.36 (true) to 42782.81 (if believed), `sales_tax_total` from 119092.31 (true) to 118613.46 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

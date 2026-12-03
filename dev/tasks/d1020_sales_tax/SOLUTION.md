# Solution note: d1020_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 3879.34
- `sales_tax_tx`: 2404.79
- `sales_tax_fl`: 1835.16
- `sales_tax_il`: 1398.88
- `sales_tax_oh`: 1253.3
- `sales_tax_ny`: 934.67
- `sales_tax_tn`: 888.63
- `sales_tax_az`: 831.28
- `sales_tax_other_states`: 7249.86
- `sales_tax_total`: 20675.91

## What moves the answer

- **swap** moves `sales_tax_ca` from 3879.34 (true) to 3864.34 (if believed), `sales_tax_tx` from 2404.79 (true) to 2399.45 (if believed), `sales_tax_fl` from 1835.16 (true) to 1826.45 (if believed), `sales_tax_oh` from 1253.3 (true) to 1237.56 (if believed), `sales_tax_ny` from 934.67 (true) to 926.93 (if believed), `sales_tax_tn` from 888.63 (true) to 877.05 (if believed), `sales_tax_az` from 831.28 (true) to 824.46 (if believed), `sales_tax_other_states` from 7249.86 (true) to 7200.46 (if believed), `sales_tax_total` from 20675.91 (true) to 20555.58 (if believed)
  Orders in this store that carry it (first 12): #4100, #4151, #4179, #4191, #4215, #4223, #4351, #4353, #4422, #4448, #4459, #4567
- **store_time** moves `sales_tax_ca` from 3879.34 (true) to 3912.31 (if believed), `sales_tax_tx` from 2404.79 (true) to 2437.13 (if believed), `sales_tax_fl` from 1835.16 (true) to 1822.06 (if believed), `sales_tax_il` from 1398.88 (true) to 1439.71 (if believed), `sales_tax_oh` from 1253.3 (true) to 1247.41 (if believed), `sales_tax_ny` from 934.67 (true) to 950.18 (if believed), `sales_tax_tn` from 888.63 (true) to 881.3 (if believed), `sales_tax_az` from 831.28 (true) to 824.53 (if believed), `sales_tax_other_states` from 7249.86 (true) to 7209.06 (if believed), `sales_tax_total` from 20675.91 (true) to 20723.69 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

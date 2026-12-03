# Solution note: d1037_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 6940.33
- `sales_tax_ca`: 6375.45
- `sales_tax_fl`: 4473.26
- `sales_tax_ny`: 3345.37
- `sales_tax_il`: 2925.48
- `sales_tax_oh`: 2755.8
- `sales_tax_ga`: 1946.38
- `sales_tax_nj`: 1920.42
- `sales_tax_other_states`: 25391.82
- `sales_tax_total`: 56074.31

## What moves the answer

- **swap** moves `sales_tax_tx` from 6940.33 (true) to 6903.03 (if believed), `sales_tax_ca` from 6375.45 (true) to 6361.78 (if believed), `sales_tax_fl` from 4473.26 (true) to 4457.63 (if believed), `sales_tax_ny` from 3345.37 (true) to 3335.3 (if believed), `sales_tax_il` from 2925.48 (true) to 2922.17 (if believed), `sales_tax_oh` from 2755.8 (true) to 2738.09 (if believed), `sales_tax_ga` from 1946.38 (true) to 1940.25 (if believed), `sales_tax_nj` from 1920.42 (true) to 1914.53 (if believed), `sales_tax_other_states` from 25391.82 (true) to 25332.26 (if believed), `sales_tax_total` from 56074.31 (true) to 55905.04 (if believed)
  Orders in this store that carry it (first 12): WS-5278, WS-5309, WS-5348, WS-5349, WS-5371, WS-5521, WS-5549, WS-5563, WS-5593, WS-5618, WS-5746, WS-5775
- **store_time** moves `sales_tax_tx` from 6940.33 (true) to 7030.96 (if believed), `sales_tax_ca` from 6375.45 (true) to 6424.05 (if believed), `sales_tax_oh` from 2755.8 (true) to 2765.28 (if believed), `sales_tax_ga` from 1946.38 (true) to 1958.09 (if believed), `sales_tax_other_states` from 25391.82 (true) to 25545.31 (if believed), `sales_tax_total` from 56074.31 (true) to 56388.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

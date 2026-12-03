# Solution note: d1007_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 2929.78
- `sales_tax_tx`: 1839.73
- `sales_tax_il`: 864.8
- `sales_tax_fl`: 798.07
- `sales_tax_oh`: 648.59
- `sales_tax_mi`: 544.21
- `sales_tax_va`: 425.61
- `sales_tax_az`: 418.67
- `sales_tax_other_states`: 309.39
- `sales_tax_total`: 8778.85

## What moves the answer

- **failed_refund** moves `sales_tax_mi` from 544.21 (true) to 542.91 (if believed), `sales_tax_other_states` from 309.39 (true) to 307.76 (if believed), `sales_tax_total` from 8778.85 (true) to 8775.92 (if believed)
  Orders in this store that carry it (first 4): #13173, #15936, #17113, #19918
- **swap** moves `sales_tax_ca` from 2929.78 (true) to 2901.85 (if believed), `sales_tax_tx` from 1839.73 (true) to 1821.53 (if believed), `sales_tax_il` from 864.8 (true) to 857.92 (if believed), `sales_tax_fl` from 798.07 (true) to 787.34 (if believed), `sales_tax_mi` from 544.21 (true) to 532.95 (if believed), `sales_tax_va` from 425.61 (true) to 423.82 (if believed), `sales_tax_az` from 418.67 (true) to 416.57 (if believed), `sales_tax_total` from 8778.85 (true) to 8699.96 (if believed)
  Orders in this store that carry it (first 12): #1800, #1863, #1920, #1942, #1949, #1976, #1982, #2077, #2146, #2235, #2318, #2374
- **store_time** moves `sales_tax_ca` from 2929.78 (true) to 2907.19 (if believed), `sales_tax_tx` from 1839.73 (true) to 1809.24 (if believed), `sales_tax_il` from 864.8 (true) to 864.59 (if believed), `sales_tax_fl` from 798.07 (true) to 807.87 (if believed), `sales_tax_oh` from 648.59 (true) to 647.22 (if believed), `sales_tax_mi` from 544.21 (true) to 550.63 (if believed), `sales_tax_va` from 425.61 (true) to 421.28 (if believed), `sales_tax_other_states` from 309.39 (true) to 310.53 (if believed), `sales_tax_total` from 8778.85 (true) to 8737.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

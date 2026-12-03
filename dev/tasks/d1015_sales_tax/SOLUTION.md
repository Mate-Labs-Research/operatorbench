# Solution note: d1015_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 3482.96
- `sales_tax_fl`: 1704.07
- `sales_tax_tx`: 1670.27
- `sales_tax_pa`: 1182.21
- `sales_tax_ny`: 962.0
- `sales_tax_nj`: 774.12
- `sales_tax_oh`: 680.19
- `sales_tax_ga`: 646.73
- `sales_tax_wa`: 642.92
- `sales_tax_il`: 628.6
- `sales_tax_other_states`: 7539.72
- `sales_tax_total`: 19913.79

## What moves the answer

- **failed_refund** moves `sales_tax_ca` from 3482.96 (true) to 3482.6 (if believed), `sales_tax_ny` from 962.0 (true) to 959.86 (if believed), `sales_tax_total` from 19913.79 (true) to 19911.29 (if believed)
  Orders in this store that carry it (first 6): #6799, #13872, #20086, #21938, #24458, #28769
- **store_time** moves `sales_tax_ca` from 3482.96 (true) to 3435.22 (if believed), `sales_tax_tx` from 1670.27 (true) to 1676.03 (if believed), `sales_tax_fl` from 1704.07 (true) to 1657.81 (if believed), `sales_tax_pa` from 1182.21 (true) to 1154.02 (if believed), `sales_tax_ny` from 962.0 (true) to 972.6 (if believed), `sales_tax_nj` from 774.12 (true) to 753.96 (if believed), `sales_tax_oh` from 680.19 (true) to 680.0 (if believed), `sales_tax_wa` from 642.92 (true) to 641.22 (if believed), `sales_tax_ga` from 646.73 (true) to 632.12 (if believed), `sales_tax_il` from 628.6 (true) to 631.74 (if believed), `sales_tax_other_states` from 7539.72 (true) to 7454.77 (if believed), `sales_tax_total` from 19913.79 (true) to 19689.49 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

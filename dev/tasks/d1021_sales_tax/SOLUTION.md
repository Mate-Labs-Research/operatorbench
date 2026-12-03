# Solution note: d1021_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 3132.61
- `sales_tax_tx`: 2599.99
- `sales_tax_il`: 1106.38
- `sales_tax_oh`: 804.95
- `sales_tax_fl`: 681.4
- `sales_tax_ny`: 663.46
- `sales_tax_az`: 527.82
- `sales_tax_ma`: 368.75
- `sales_tax_other_states`: 310.72
- `sales_tax_total`: 10196.08

## What moves the answer

- **swap** moves `sales_tax_ca` from 3132.61 (true) to 3125.7 (if believed), `sales_tax_ny` from 663.46 (true) to 662.08 (if believed), `sales_tax_total` from 10196.08 (true) to 10187.79 (if believed)
  Orders in this store that carry it (first 12): #6372, #7083, #7684, #7865, #8173, #8288, #9039, #10886, #11133, #11632, #12463, #12890
- **store_time** moves `sales_tax_tx` from 2599.99 (true) to 2621.08 (if believed), `sales_tax_il` from 1106.38 (true) to 1111.98 (if believed), `sales_tax_ny` from 663.46 (true) to 651.96 (if believed), `sales_tax_total` from 10196.08 (true) to 10211.27 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

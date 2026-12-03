# Solution note: d1038_sales_tax

Family: sales_tax (finance). Draw: natural.

## Answer

- `sales_tax_tx`: 1826.01
- `sales_tax_il`: 440.36
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 2266.37

## What moves the answer

- **addon** moves `sales_tax_il` from 440.36 (true) to 442.13 (if believed), `sales_tax_total` from 2266.37 (true) to 2268.14 (if believed)
  Orders in this store that carry it (first 5): #9134-US, #19667-US, #25813-US, #28880-US, #32695-US
- **store_time** moves `sales_tax_tx` from 1826.01 (true) to 1840.88 (if believed), `sales_tax_il` from 440.36 (true) to 440.95 (if believed), `sales_tax_total` from 2266.37 (true) to 2281.83 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

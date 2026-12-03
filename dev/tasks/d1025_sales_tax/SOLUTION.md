# Solution note: d1025_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 1980.37
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 1980.37

## What moves the answer

- **swap** moves `sales_tax_tx` from 1980.37 (true) to 1977.61 (if believed), `sales_tax_total` from 1980.37 (true) to 1977.61 (if believed)
  Orders in this store that carry it (first 12): #8183, #8744, #8885, #9590, #10796, #13396, #13957, #15231, #15986, #16633, #17266, #17630
- **store_time** moves `sales_tax_tx` from 1980.37 (true) to 1982.05 (if believed), `sales_tax_total` from 1980.37 (true) to 1982.05 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1001_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 4767.62
- `sales_tax_ar`: 223.43
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 4991.05

## What moves the answer

- **swap** moves `sales_tax_ca` from 4767.62 (true) to 4754.96 (if believed), `sales_tax_total` from 4991.05 (true) to 4978.39 (if believed)
  Orders in this store that carry it (first 12): #5301, #5742, #6060, #6354, #6926, #8142, #8930, #11386, #11892, #11957, #12477, #12536
- **store_time** moves `sales_tax_ca` from 4767.62 (true) to 4759.52 (if believed), `sales_tax_total` from 4991.05 (true) to 4982.95 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

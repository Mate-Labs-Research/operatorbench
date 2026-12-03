# Solution note: d1041_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 7960.8
- `sales_tax_sc`: 1018.56
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 8979.36

## What moves the answer

- **addon** moves `sales_tax_tx` from 7960.8 (true) to 7965.74 (if believed), `sales_tax_total` from 8979.36 (true) to 8984.3 (if believed)
  Orders in this store that carry it (first 12): STU4234, STU4436, STU4627, STU5079, STU5385, STU5681, STU5961, STU8421, STU8911, STU9214, STU9501, STU9771
- **store_time** moves `sales_tax_tx` from 7960.8 (true) to 7973.19 (if believed), `sales_tax_sc` from 1018.56 (true) to 1001.63 (if believed), `sales_tax_total` from 8979.36 (true) to 8974.82 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

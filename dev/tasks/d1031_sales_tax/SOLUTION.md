# Solution note: d1031_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 19895.52
- `sales_tax_tx`: 11394.84
- `sales_tax_fl`: 11148.91
- `sales_tax_pa`: 6548.72
- `sales_tax_oh`: 5129.91
- `sales_tax_nc`: 5035.15
- `sales_tax_nj`: 4834.52
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 63987.57

## What moves the answer

- **failed_refund** moves `sales_tax_tx` from 11394.84 (true) to 11378.77 (if believed), `sales_tax_total` from 63987.57 (true) to 63971.5 (if believed)
  Orders in this store that carry it (first 4): #8795, #11452, #14152, #15606
- **addon** moves `sales_tax_ca` from 19895.52 (true) to 19915.35 (if believed), `sales_tax_total` from 63987.57 (true) to 64007.4 (if believed)
  Orders in this store that carry it (first 3): #8871, #12640, #14852
- **store_time** moves `sales_tax_ca` from 19895.52 (true) to 19999.6 (if believed), `sales_tax_tx` from 11394.84 (true) to 11401.03 (if believed), `sales_tax_fl` from 11148.91 (true) to 11167.3 (if believed), `sales_tax_pa` from 6548.72 (true) to 6510.95 (if believed), `sales_tax_oh` from 5129.91 (true) to 5172.6 (if believed), `sales_tax_nc` from 5035.15 (true) to 5003.48 (if believed), `sales_tax_nj` from 4834.52 (true) to 4859.7 (if believed), `sales_tax_total` from 63987.57 (true) to 64114.66 (if believed)
- **test_flag** moves `sales_tax_tx` from 11394.84 (true) to 11420.93 (if believed), `sales_tax_nc` from 5035.15 (true) to 5035.57 (if believed), `sales_tax_total` from 63987.57 (true) to 64014.08 (if believed)
  Orders in this store that carry it (first 12): #9171, #9753, #10835, #13135, #14718, #15034, #15689, #16012, #16193, #16415, #16509, #18257

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

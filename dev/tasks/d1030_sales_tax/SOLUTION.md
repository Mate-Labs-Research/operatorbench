# Solution note: d1030_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_on`: 166994.11
- `sales_tax_qc`: 110097.84
- `sales_tax_bc`: 56824.26
- `sales_tax_ab`: 15064.37
- `sales_tax_nb`: 14472.55
- `sales_tax_sk`: 14374.6
- `sales_tax_other_provinces`: 34912.23
- `sales_tax_total`: 412739.96

## What moves the answer

- **swap** moves `sales_tax_on` from 166994.11 (true) to 166292.31 (if believed), `sales_tax_qc` from 110097.84 (true) to 109705.51 (if believed), `sales_tax_bc` from 56824.26 (true) to 56542.07 (if believed), `sales_tax_ab` from 15064.37 (true) to 14973.73 (if believed), `sales_tax_nb` from 14472.55 (true) to 14413.94 (if believed), `sales_tax_sk` from 14374.6 (true) to 14369.83 (if believed), `sales_tax_other_provinces` from 34912.23 (true) to 34706.71 (if believed), `sales_tax_total` from 412739.96 (true) to 411004.1 (if believed)
  Orders in this store that carry it (first 12): #4566, #4649, #4666, #4705, #4716, #4814, #4846, #4847, #4890, #5162, #5197, #5237
- **imported** moves `sales_tax_on` from 166994.11 (true) to 167005.59 (if believed), `sales_tax_total` from 412739.96 (true) to 412751.44 (if believed)
  Orders in this store that carry it (first 12): #5576, #6559, #8678, #8916, #10440, #10707, #11553, #17096, #18998, #19216, #19834, #19913
- **store_time** moves `sales_tax_on` from 166994.11 (true) to 167152.42 (if believed), `sales_tax_qc` from 110097.84 (true) to 109796.41 (if believed), `sales_tax_bc` from 56824.26 (true) to 57186.34 (if believed), `sales_tax_ab` from 15064.37 (true) to 15105.1 (if believed), `sales_tax_nb` from 14472.55 (true) to 14464.98 (if believed), `sales_tax_other_provinces` from 34912.23 (true) to 34880.38 (if believed), `sales_tax_total` from 412739.96 (true) to 412960.23 (if believed)
- **test_flag** moves `sales_tax_on` from 166994.11 (true) to 167020.5 (if believed), `sales_tax_bc` from 56824.26 (true) to 56829.54 (if believed), `sales_tax_total` from 412739.96 (true) to 412771.63 (if believed)
  Orders in this store that carry it (first 12): #4945, #5607, #7260, #7485, #8682, #9204, #10456, #10654, #10993, #12142, #12630, #12703

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

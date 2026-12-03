# Solution note: d1022_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 3559.18
- `sales_tax_ca`: 2160.49
- `sales_tax_fl`: 1678.76
- `sales_tax_ny`: 1128.51
- `sales_tax_nc`: 1110.37
- `sales_tax_il`: 955.63
- `sales_tax_nj`: 834.38
- `sales_tax_pa`: 815.18
- `sales_tax_other_states`: 5092.51
- `sales_tax_total`: 17335.01

## What moves the answer

- **typed_payment** moves `sales_tax_other_states` from 5092.51 (true) to 5093.56 (if believed), `sales_tax_total` from 17335.01 (true) to 17336.06 (if believed)
  Orders in this store that carry it (first 11): #5856, #6810, #7640, #7885, #10523, #11192, #11930, #15584, #16315, #16413, #21921
- **store_time** moves `sales_tax_tx` from 3559.18 (true) to 3576.51 (if believed), `sales_tax_ca` from 2160.49 (true) to 2174.48 (if believed), `sales_tax_fl` from 1678.76 (true) to 1681.12 (if believed), `sales_tax_ny` from 1128.51 (true) to 1123.28 (if believed), `sales_tax_nc` from 1110.37 (true) to 1108.98 (if believed), `sales_tax_il` from 955.63 (true) to 958.68 (if believed), `sales_tax_nj` from 834.38 (true) to 831.6 (if believed), `sales_tax_pa` from 815.18 (true) to 810.04 (if believed), `sales_tax_other_states` from 5092.51 (true) to 5080.35 (if believed), `sales_tax_total` from 17335.01 (true) to 17345.04 (if believed)
- **test_flag** moves `sales_tax_tx` from 3559.18 (true) to 3565.67 (if believed), `sales_tax_ca` from 2160.49 (true) to 2166.81 (if believed), `sales_tax_ny` from 1128.51 (true) to 1129.12 (if believed), `sales_tax_nc` from 1110.37 (true) to 1112.84 (if believed), `sales_tax_total` from 17335.01 (true) to 17350.9 (if believed)
  Orders in this store that carry it (first 12): #1505, #1676, #2131, #3534, #4255, #4787, #5335, #5856, #6304, #6688, #6810, #7605
- **paid_status** moves `sales_tax_other_states` from 5092.51 (true) to 5093.56 (if believed), `sales_tax_total` from 17335.01 (true) to 17336.06 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

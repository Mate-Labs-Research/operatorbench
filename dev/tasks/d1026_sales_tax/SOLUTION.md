# Solution note: d1026_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 9218.5
- `sales_tax_tx`: 7073.0
- `sales_tax_sd`: 445.84
- `sales_tax_other_states`: 0.0
- `sales_tax_total`: 16737.34

## What moves the answer

- **typed_payment** moves `sales_tax_ca` from 9218.5 (true) to 9230.05 (if believed), `sales_tax_total` from 16737.34 (true) to 16748.89 (if believed)
  Orders in this store that carry it (first 5): MS-8026, MS-12778, MS-15043, MS-17296, MS-18991
- **failed_refund** moves `sales_tax_tx` from 7073.0 (true) to 7058.77 (if believed), `sales_tax_total` from 16737.34 (true) to 16723.11 (if believed)
  Orders in this store that carry it (first 10): MS-7806, MS-9176, MS-12831, MS-12943, MS-13583, MS-18506, MS-20169, MS-20641, MS-21049, MS-21639
- **addon** moves `sales_tax_ca` from 9218.5 (true) to 9223.68 (if believed), `sales_tax_tx` from 7073.0 (true) to 7080.42 (if believed), `sales_tax_total` from 16737.34 (true) to 16749.94 (if believed)
  Orders in this store that carry it (first 12): MS-7608, MS-8260, MS-8650, MS-9153, MS-9807, MS-10255, MS-11283, MS-11974, MS-12614, MS-13601, MS-14430, MS-14638
- **store_time** moves `sales_tax_ca` from 9218.5 (true) to 9115.85 (if believed), `sales_tax_tx` from 7073.0 (true) to 7035.31 (if believed), `sales_tax_total` from 16737.34 (true) to 16597.0 (if believed)
- **paid_status** moves `sales_tax_ca` from 9218.5 (true) to 9230.05 (if believed), `sales_tax_total` from 16737.34 (true) to 16748.89 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

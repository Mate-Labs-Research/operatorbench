# Solution note: d1012_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_ca`: 7815.88
- `sales_tax_tx`: 7737.45
- `sales_tax_fl`: 3377.88
- `sales_tax_oh`: 2489.97
- `sales_tax_ny`: 1711.11
- `sales_tax_nc`: 1577.18
- `sales_tax_tn`: 1483.42
- `sales_tax_pa`: 1412.07
- `sales_tax_wi`: 1259.97
- `sales_tax_mi`: 1221.48
- `sales_tax_other_states`: 14350.62
- `sales_tax_total`: 44437.03

## What moves the answer

- **addon** moves `sales_tax_wi` from 1259.97 (true) to 1265.53 (if believed), `sales_tax_other_states` from 14350.62 (true) to 14354.37 (if believed), `sales_tax_total` from 44437.03 (true) to 44446.34 (if believed)
  Orders in this store that carry it (first 12): #4418, #5395, #5757, #5907, #8036, #8722, #11983, #12555, #12686, #13328, #13588, #14698
- **store_time** moves `sales_tax_ca` from 7815.88 (true) to 7785.14 (if believed), `sales_tax_tx` from 7737.45 (true) to 7489.15 (if believed), `sales_tax_fl` from 3377.88 (true) to 3323.54 (if believed), `sales_tax_oh` from 2489.97 (true) to 2465.92 (if believed), `sales_tax_ny` from 1711.11 (true) to 1704.52 (if believed), `sales_tax_nc` from 1577.18 (true) to 1542.43 (if believed), `sales_tax_tn` from 1483.42 (true) to 1495.75 (if believed), `sales_tax_pa` from 1412.07 (true) to 1389.6 (if believed), `sales_tax_mi` from 1221.48 (true) to 1208.0 (if believed), `sales_tax_other_states` from 14350.62 (true) to 14154.17 (if believed), `sales_tax_total` from 44437.03 (true) to 43818.19 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

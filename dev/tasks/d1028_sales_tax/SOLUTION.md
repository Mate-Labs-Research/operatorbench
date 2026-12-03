# Solution note: d1028_sales_tax

Family: sales_tax (finance). Draw: adversarial.

## Answer

- `sales_tax_tx`: 4150.43
- `sales_tax_fl`: 3711.32
- `sales_tax_ca`: 3224.81
- `sales_tax_il`: 1736.9
- `sales_tax_pa`: 1701.21
- `sales_tax_nc`: 1472.67
- `sales_tax_other_states`: 6506.32
- `sales_tax_total`: 22503.66

## What moves the answer

- **addon** moves `sales_tax_other_states` from 6506.32 (true) to 6508.81 (if believed), `sales_tax_total` from 22503.66 (true) to 22506.15 (if believed)
  Orders in this store that carry it (first 2): #PW5310, #PW21270
- **store_time** moves `sales_tax_tx` from 4150.43 (true) to 4147.54 (if believed), `sales_tax_ca` from 3224.81 (true) to 3202.35 (if believed), `sales_tax_il` from 1736.9 (true) to 1721.38 (if believed), `sales_tax_pa` from 1701.21 (true) to 1696.97 (if believed), `sales_tax_nc` from 1472.67 (true) to 1455.05 (if believed), `sales_tax_other_states` from 6506.32 (true) to 6470.35 (if believed), `sales_tax_total` from 22503.66 (true) to 22404.96 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1013_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_boots`: 92
- `units_sandals`: 133
- `units_sneakers`: 79
- `units_care`: 99
- `sales_boots`: 15647.16
- `sales_sandals`: 8618.75
- `sales_sneakers`: 7643.17
- `sales_care`: 1670.4

## What moves the answer

- **store_time** moves `units_boots` from 92 (true) to 96 (if believed), `units_sandals` from 133 (true) to 131 (if believed), `units_sneakers` from 79 (true) to 73 (if believed), `units_care` from 99 (true) to 98 (if believed), `sales_boots` from 15647.16 (true) to 16593.1 (if believed), `sales_sandals` from 8618.75 (true) to 8495.72 (if believed), `sales_sneakers` from 7643.17 (true) to 7088.51 (if believed), `sales_care` from 1670.4 (true) to 1664.61 (if believed)
- **paid_status** moves `units_boots` from 92 (true) to 93 (if believed), `units_sandals` from 133 (true) to 134 (if believed), `units_care` from 99 (true) to 101 (if believed)
  Orders in this store that carry it (first 12): #4378, #4410, #4481, #4700, #4935, #4979, #5260, #5385, #5411, #5444, #5478, #5502

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

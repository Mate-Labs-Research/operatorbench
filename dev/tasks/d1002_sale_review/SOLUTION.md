# Solution note: d1002_sale_review

Family: sale_review (operations). Draw: natural.

## Answer

- `units_beds`: 90
- `units_food`: 212
- `units_treats`: 528
- `units_toys`: 114
- `units_bundles`: 15
- `sales_beds`: 10954.41
- `sales_food`: 9290.24
- `sales_treats`: 6331.78
- `sales_toys`: 1958.93
- `sales_bundles`: 945.0

## What moves the answer

- **set_pieces** moves `units_bundles` from 15 (true) to 45 (if believed)
  Orders in this store that carry it (first 12): #6894, #6922, #6940, #6976, #6984, #6992, #6995, #7010, #7019, #7036, #7055, #7065
- **store_time** moves `units_food` from 212 (true) to 202 (if believed), `units_treats` from 528 (true) to 522 (if believed), `units_toys` from 114 (true) to 108 (if believed), `units_bundles` from 15 (true) to 14 (if believed), `sales_food` from 9290.24 (true) to 8656.53 (if believed), `sales_treats` from 6331.78 (true) to 6278.23 (if believed), `sales_toys` from 1958.93 (true) to 1843.35 (if believed), `sales_bundles` from 945.0 (true) to 869.4 (if believed)
- **paid_status** moves `units_beds` from 90 (true) to 127 (if believed), `units_food` from 212 (true) to 248 (if believed), `units_treats` from 528 (true) to 559 (if believed), `units_toys` from 114 (true) to 135 (if believed)
  Orders in this store that carry it (first 12): #6869, #6878, #6879, #6882, #6893, #6895, #6898, #6899, #6903, #6906, #6908, #6912

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1034_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_blankets`: 398
- `units_sheets`: 333
- `units_pillows`: 558
- `units_towels`: 392
- `units_bath_sets`: 48
- `sales_blankets`: 53974.33
- `sales_sheets`: 46501.46
- `sales_pillows`: 27215.91
- `sales_towels`: 15696.43
- `sales_bath_sets`: 4762.0

## What moves the answer

- **addon** moves `units_blankets` from 398 (true) to 399 (if believed), `sales_blankets` from 53974.33 (true) to 54067.92 (if believed)
  Orders in this store that carry it (first 12): #7383, #7523, #7845, #8121, #8430, #8805, #9649, #10182, #10197, #12796, #13215, #13300
- **set_pieces** moves `units_bath_sets` from 48 (true) to 144 (if believed)
  Orders in this store that carry it (first 12): #6857, #6889, #6913, #6934, #6938, #6945, #6946, #6957, #6981, #6988, #7006, #7030
- **store_time** moves `units_blankets` from 398 (true) to 397 (if believed), `units_sheets` from 333 (true) to 327 (if believed), `units_pillows` from 558 (true) to 552 (if believed), `units_towels` from 392 (true) to 391 (if believed), `units_bath_sets` from 48 (true) to 45 (if believed), `sales_blankets` from 53974.33 (true) to 54027.99 (if believed), `sales_sheets` from 46501.46 (true) to 46301.27 (if believed), `sales_pillows` from 27215.91 (true) to 27304.8 (if believed), `sales_towels` from 15696.43 (true) to 15692.26 (if believed), `sales_bath_sets` from 4762.0 (true) to 4464.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

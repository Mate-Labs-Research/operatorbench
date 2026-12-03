# Solution note: d1008_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_pants`: 713
- `units_tops`: 517
- `units_no_product_type`: 285
- `units_dresses`: 164
- `sales_pants`: 55527.1
- `sales_tops`: 29746.26
- `sales_no_product_type`: 11604.6
- `sales_dresses`: 9363.75

## What moves the answer

- **imported** moves `units_pants` from 713 (true) to 714 (if believed), `units_tops` from 517 (true) to 520 (if believed), `units_no_product_type` from 285 (true) to 286 (if believed), `sales_pants` from 55527.1 (true) to 55617.67 (if believed), `sales_tops` from 29746.26 (true) to 29944.06 (if believed), `sales_no_product_type` from 11604.6 (true) to 11647.8 (if believed)
  Orders in this store that carry it (first 12): #9235, #9244, #9250, #9304, #9314, #9317, #9320, #9323, #9336, #9361, #9365, #9368
- **store_time** moves `units_pants` from 713 (true) to 699 (if believed), `units_tops` from 517 (true) to 502 (if believed), `units_no_product_type` from 285 (true) to 280 (if believed), `sales_pants` from 55527.1 (true) to 54620.97 (if believed), `sales_tops` from 29746.26 (true) to 28976.54 (if believed), `sales_no_product_type` from 11604.6 (true) to 11400.38 (if believed), `sales_dresses` from 9363.75 (true) to 9409.12 (if believed)
- **paid_status** moves `units_pants` from 713 (true) to 714 (if believed), `units_tops` from 517 (true) to 522 (if believed), `units_no_product_type` from 285 (true) to 288 (if believed), `units_dresses` from 164 (true) to 166 (if believed)
  Orders in this store that carry it (first 12): #9284, #9396, #9558, #9573, #9672, #9731, #10175, #10269, #10451, #10518, #11203, #11435

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1029_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_equipment`: 368
- `units_merch`: 409
- `units_coffee`: 329
- `units_tasting_sets`: 30
- `sales_equipment`: 27481.19
- `sales_merch`: 7710.29
- `sales_coffee`: 4812.59
- `sales_tasting_sets`: 1056.0

## What moves the answer

- **set_pieces** moves `units_tasting_sets` from 30 (true) to 90 (if believed)
  Orders in this store that carry it (first 12): #9345, #9369, #9385, #9387, #9396, #9405, #9429, #9442, #9445, #9448, #9470, #9485
- **store_time** moves `units_equipment` from 368 (true) to 333 (if believed), `units_merch` from 409 (true) to 369 (if believed), `units_coffee` from 329 (true) to 318 (if believed), `units_tasting_sets` from 30 (true) to 28 (if believed), `sales_equipment` from 27481.19 (true) to 25442.33 (if believed), `sales_merch` from 7710.29 (true) to 6948.47 (if believed), `sales_coffee` from 4812.59 (true) to 4624.97 (if believed), `sales_tasting_sets` from 1056.0 (true) to 985.6 (if believed)
- **no_feed** moves `units_equipment` from 368 (true) to 362 (if believed), `units_merch` from 409 (true) to 391 (if believed), `units_coffee` from 329 (true) to 319 (if believed), `units_tasting_sets` from 30 (true) to 29 (if believed), `sales_equipment` from 27481.19 (true) to 26920.45 (if believed), `sales_merch` from 7710.29 (true) to 7324.08 (if believed), `sales_coffee` from 4812.59 (true) to 4634.32 (if believed), `sales_tasting_sets` from 1056.0 (true) to 1020.8 (if believed)
  Orders in this store that carry it (first 12): #9342, #9345, #9354, #9384, #9387, #9389, #9393, #9407, #9417, #9425, #9430, #9441
- **paid_status** moves `units_equipment` from 368 (true) to 373 (if believed), `units_merch` from 409 (true) to 419 (if believed), `units_coffee` from 329 (true) to 337 (if believed)
  Orders in this store that carry it (first 12): #9356, #9426, #9524, #9647, #9680, #9726, #9745, #9901, #10037, #10081, #10256, #10289

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

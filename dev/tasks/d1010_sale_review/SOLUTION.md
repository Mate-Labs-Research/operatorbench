# Solution note: d1010_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_accessories`: 596
- `units_candles`: 270
- `units_room_sprays`: 386
- `units_diffusers`: 145
- `units_gift_sets`: 56
- `units_no_product_type`: 95
- `sales_accessories`: 17901.22
- `sales_candles`: 10887.02
- `sales_room_sprays`: 8581.29
- `sales_diffusers`: 6333.4
- `sales_gift_sets`: 3045.94
- `sales_no_product_type`: 1993.32

## What moves the answer

- **set_pieces** moves `units_gift_sets` from 56 (true) to 224 (if believed)
  Orders in this store that carry it (first 12): JUN4344, JUN4386, JUN4398, JUN4418, JUN4432, JUN4435, JUN4481, JUN4484, JUN4528, JUN4577, JUN4579, JUN4585
- **store_time** moves `units_accessories` from 596 (true) to 577 (if believed), `units_candles` from 270 (true) to 256 (if believed), `units_room_sprays` from 386 (true) to 365 (if believed), `units_diffusers` from 145 (true) to 143 (if believed), `units_gift_sets` from 56 (true) to 52 (if believed), `units_no_product_type` from 95 (true) to 91 (if believed), `sales_accessories` from 17901.22 (true) to 17426.41 (if believed), `sales_candles` from 10887.02 (true) to 10440.63 (if believed), `sales_room_sprays` from 8581.29 (true) to 8116.3 (if believed), `sales_diffusers` from 6333.4 (true) to 6372.43 (if believed), `sales_gift_sets` from 3045.94 (true) to 2830.43 (if believed), `sales_no_product_type` from 1993.32 (true) to 1937.72 (if believed)
- **cancel_refund** moves `units_candles` from 270 (true) to 271 (if believed), `units_room_sprays` from 386 (true) to 387 (if believed), `sales_candles` from 10887.02 (true) to 10936.32 (if believed), `sales_room_sprays` from 8581.29 (true) to 8609.34 (if believed)
  Orders in this store that carry it (first 12): JUN7523, JUN8079, JUN8965, JUN9789, JUN10718, JUN11155, JUN12081, JUN15060, JUN17802, JUN17960, JUN18300, JUN19404
- **no_feed** moves `units_accessories` from 596 (true) to 594 (if believed), `units_candles` from 270 (true) to 268 (if believed), `units_room_sprays` from 386 (true) to 385 (if believed), `sales_accessories` from 17901.22 (true) to 17841.72 (if believed), `sales_candles` from 10887.02 (true) to 10816.47 (if believed), `sales_room_sprays` from 8581.29 (true) to 8559.19 (if believed)
  Orders in this store that carry it (first 12): JUN4342, JUN4345, JUN4346, JUN4350, JUN4352, JUN4353, JUN4354, JUN4356, JUN4358, JUN4359, JUN4361, JUN4362
- **paid_status** moves `units_accessories` from 596 (true) to 607 (if believed), `units_candles` from 270 (true) to 280 (if believed), `units_room_sprays` from 386 (true) to 396 (if believed), `units_diffusers` from 145 (true) to 147 (if believed)
  Orders in this store that carry it (first 12): JUN4483, JUN4505, JUN4521, JUN4599, JUN4656, JUN4780, JUN4839, JUN4881, JUN4911, JUN5025, JUN5209, JUN5269

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

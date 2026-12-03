# Solution note: d1028_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_candles`: 829
- `units_no_product_type`: 538
- `units_room_sprays`: 448
- `units_diffusers`: 222
- `units_accessories`: 323
- `units_gift_sets`: 12
- `sales_candles`: 26397.55
- `sales_no_product_type`: 21927.26
- `sales_room_sprays`: 11382.1
- `sales_diffusers`: 10469.4
- `sales_accessories`: 9221.43
- `sales_gift_sets`: 785.4

## What moves the answer

- **set_pieces** moves `units_gift_sets` from 12 (true) to 48 (if believed)
  Orders in this store that carry it (first 12): #PW3290, #PW3304, #PW3329, #PW3350, #PW3357, #PW3368, #PW3375, #PW3396, #PW3438, #PW3461, #PW3479, #PW3493
- **store_time** moves `units_candles` from 829 (true) to 813 (if believed), `units_no_product_type` from 538 (true) to 537 (if believed), `units_room_sprays` from 448 (true) to 452 (if believed), `units_accessories` from 323 (true) to 314 (if believed), `sales_candles` from 26397.55 (true) to 25905.6 (if believed), `sales_no_product_type` from 21927.26 (true) to 21840.86 (if believed), `sales_room_sprays` from 11382.1 (true) to 11440.05 (if believed), `sales_diffusers` from 10469.4 (true) to 10397.84 (if believed), `sales_accessories` from 9221.43 (true) to 9004.01 (if believed)
- **cancel_refund** moves `units_diffusers` from 222 (true) to 227 (if believed), `sales_diffusers` from 10469.4 (true) to 10686.15 (if believed)
  Orders in this store that carry it (first 12): #PW3581, #PW3786, #PW4514, #PW4988, #PW5121, #PW5157, #PW6527, #PW6640, #PW7408, #PW7587, #PW8023, #PW8774
- **no_feed** moves `units_candles` from 829 (true) to 828 (if believed), `units_no_product_type` from 538 (true) to 537 (if believed), `units_room_sprays` from 448 (true) to 447 (if believed), `units_accessories` from 323 (true) to 322 (if believed), `sales_candles` from 26397.55 (true) to 26357.95 (if believed), `sales_no_product_type` from 21927.26 (true) to 21877.76 (if believed), `sales_room_sprays` from 11382.1 (true) to 11352.4 (if believed), `sales_accessories` from 9221.43 (true) to 9200.73 (if believed)
  Orders in this store that carry it (first 12): #PW3291, #PW3292, #PW3336, #PW3354, #PW3384, #PW3387, #PW3435, #PW3506, #PW3521, #PW3524, #PW3574, #PW3596

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

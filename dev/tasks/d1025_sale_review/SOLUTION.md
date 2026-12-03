# Solution note: d1025_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_board_games`: 492
- `units_no_product_type`: 492
- `units_building_sets`: 34
- `units_puzzles`: 79
- `units_plush`: 58
- `sales_board_games`: 19888.3
- `sales_no_product_type`: 15013.12
- `sales_building_sets`: 2707.25
- `sales_puzzles`: 2469.25
- `sales_plush`: 1717.0

## What moves the answer

- **store_time** moves `units_board_games` from 492 (true) to 476 (if believed), `units_no_product_type` from 492 (true) to 476 (if believed), `units_building_sets` from 34 (true) to 38 (if believed), `units_puzzles` from 79 (true) to 73 (if believed), `sales_board_games` from 19888.3 (true) to 19302.8 (if believed), `sales_no_product_type` from 15013.12 (true) to 14282.1 (if believed), `sales_building_sets` from 2707.25 (true) to 3067.77 (if believed), `sales_puzzles` from 2469.25 (true) to 2255.15 (if believed), `sales_plush` from 1717.0 (true) to 1710.96 (if believed)
- **cancel_refund** moves `units_board_games` from 492 (true) to 495 (if believed), `sales_board_games` from 19888.3 (true) to 20034.5 (if believed)
  Orders in this store that carry it (first 12): #8339, #8809, #8896, #9137, #9589, #10011, #10229, #10378, #11213, #11374, #11602, #12088
- **no_feed** moves `units_board_games` from 492 (true) to 483 (if believed), `units_no_product_type` from 492 (true) to 487 (if believed), `units_puzzles` from 79 (true) to 78 (if believed), `sales_board_games` from 19888.3 (true) to 19499.0 (if believed), `sales_no_product_type` from 15013.12 (true) to 14760.67 (if believed), `sales_puzzles` from 2469.25 (true) to 2448.0 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

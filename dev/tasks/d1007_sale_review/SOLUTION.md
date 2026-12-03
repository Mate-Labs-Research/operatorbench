# Solution note: d1007_sale_review

Family: sale_review (operations). Draw: adversarial.

## Answer

- `units_plush`: 704
- `units_building_sets`: 191
- `units_puzzles`: 391
- `units_board_games`: 188
- `sales_plush`: 13609.61
- `sales_building_sets`: 12509.43
- `sales_puzzles`: 10196.44
- `sales_board_games`: 8389.95

## What moves the answer

- **addon** moves `units_plush` from 704 (true) to 705 (if believed), `sales_plush` from 13609.61 (true) to 13643.61 (if believed)
  Orders in this store that carry it (first 4): #4662, #20115, #21790, #23673
- **store_time** moves `units_plush` from 704 (true) to 653 (if believed), `units_building_sets` from 191 (true) to 184 (if believed), `units_puzzles` from 391 (true) to 367 (if believed), `units_board_games` from 188 (true) to 174 (if believed), `sales_plush` from 13609.61 (true) to 12700.93 (if believed), `sales_building_sets` from 12509.43 (true) to 12106.14 (if believed), `sales_puzzles` from 10196.44 (true) to 9641.11 (if believed), `sales_board_games` from 8389.95 (true) to 7844.79 (if believed)
- **paid_status** moves `units_plush` from 704 (true) to 726 (if believed), `units_building_sets` from 191 (true) to 200 (if believed), `units_puzzles` from 391 (true) to 406 (if believed), `units_board_games` from 188 (true) to 197 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

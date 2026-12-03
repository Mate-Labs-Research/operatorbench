# Solution note: d1036_monthly_close

Family: monthly_close (finance). Draw: natural.

## Answer

- `orders`: 2840
- `gross_sales`: 421916.58
- `discounts`: 67954.8
- `returns`: 5530.2
- `net_sales`: 348431.58
- `shipping`: 15482.35
- `gift_card_sales`: 1700.0

## What moves the answer

- **store_time** moves `orders` from 2840 (true) to 2848 (if believed), `gross_sales` from 421916.58 (true) to 421910.61 (if believed), `discounts` from 67954.8 (true) to 68049.5 (if believed), `net_sales` from 348431.58 (true) to 348330.91 (if believed), `shipping` from 15482.35 (true) to 15592.51 (if believed)
- **test_flag** moves `orders` from 2840 (true) to 2841 (if believed), `gross_sales` from 421916.58 (true) to 422221.58 (if believed), `net_sales` from 348431.58 (true) to 348736.58 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4454, CC5401, CC5552, CC5631, CC5912, CC5993, CC6242, CC6616, CC6641, CC7663
- **kept_refund** moves `returns` from 5530.2 (true) to 6901.74 (if believed), `net_sales` from 348431.58 (true) to 347060.04 (if believed)
  Orders in this store that carry it (first 12): CC4058, CC5358, CC5635, CC5689, CC5869, CC5918, CC7378, CC7568, CC7837, CC8291, CC9540, CC9698
- **return_status** moves `returns` from 5530.2 (true) to 6901.74 (if believed), `net_sales` from 348431.58 (true) to 347060.04 (if believed)
  Orders in this store that carry it (first 12): CC4058, CC5358, CC5635, CC5689, CC5869, CC5918, CC7378, CC7568, CC7837, CC8291, CC9540, CC9698
- **no_feed** moves `orders` from 2840 (true) to 2839 (if believed), `gross_sales` from 421916.58 (true) to 421774.58 (if believed), `discounts` from 67954.8 (true) to 67919.3 (if believed), `returns` from 5530.2 (true) to 5423.7 (if believed)
  Orders in this store that carry it (first 12): CC3692, CC3810, CC4144, CC4171, CC4460, CC4474, CC4496, CC4506, CC4693, CC4717, CC4883, CC5063
- **paid_status** moves `orders` from 2840 (true) to 2856 (if believed), `gross_sales` from 421916.58 (true) to 423825.58 (if believed), `discounts` from 67954.8 (true) to 69863.8 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4476, CC5142, CC5448, CC5912, CC6048, CC6051, CC6924, CC7233, CC7424, CC7497

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1012_monthly_close

Family: monthly_close (finance). Draw: adversarial.

## Answer

- `orders`: 6147
- `gross_sales`: 1253419.0
- `discounts`: 249229.13
- `returns`: 6983.93
- `net_sales`: 997205.94
- `shipping`: 50680.95
- `gift_card_sales`: 1975.0

## What moves the answer

- **addon** moves `gross_sales` from 1253419.0 (true) to 1253555.98 (if believed), `discounts` from 249229.13 (true) to 249249.68 (if believed), `net_sales` from 997205.94 (true) to 997322.37 (if believed)
  Orders in this store that carry it (first 12): #4418, #5395, #5757, #5907, #8036, #8722, #11983, #12555, #12686, #13328, #13588, #14698
- **store_time** moves `orders` from 6147 (true) to 6009 (if believed), `gross_sales` from 1253419.0 (true) to 1224985.56 (if believed), `discounts` from 249229.13 (true) to 239401.26 (if believed), `net_sales` from 997205.94 (true) to 978600.37 (if believed), `shipping` from 50680.95 (true) to 49503.21 (if believed), `gift_card_sales` from 1975.0 (true) to 1875.0 (if believed)
- **cancel_refund** moves `orders` from 6147 (true) to 6149 (if believed), `gross_sales` from 1253419.0 (true) to 1253561.98 (if believed), `discounts` from 249229.13 (true) to 249272.3 (if believed), `returns` from 6983.93 (true) to 7083.74 (if believed), `shipping` from 50680.95 (true) to 50700.03 (if believed)
  Orders in this store that carry it (first 12): #4289, #5638, #7382, #8056, #8668, #11862, #14273, #14307, #18138, #18878, #18893, #18905
- **kept_refund** moves `returns` from 6983.93 (true) to 7357.92 (if believed), `net_sales` from 997205.94 (true) to 996831.95 (if believed)
  Orders in this store that carry it (first 12): #3129, #3147, #3727, #5630, #6130, #7036, #7670, #8059, #8186, #8975, #9226, #9368
- **return_status** moves `returns` from 6983.93 (true) to 6665.5 (if believed), `net_sales` from 997205.94 (true) to 997524.37 (if believed)
  Orders in this store that carry it (first 12): #2742, #3129, #3147, #3727, #3894, #5630, #5768, #5782, #6130, #7036, #7442, #7670
- **no_feed** moves `orders` from 6147 (true) to 6141 (if believed), `gross_sales` from 1253419.0 (true) to 1252296.07 (if believed), `discounts` from 249229.13 (true) to 249136.14 (if believed), `returns` from 6983.93 (true) to 4786.8 (if believed), `net_sales` from 997205.94 (true) to 998373.13 (if believed), `shipping` from 50680.95 (true) to 50649.47 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `orders` from 6147 (true) to 6303 (if believed), `gross_sales` from 1253419.0 (true) to 1292056.8 (if believed), `discounts` from 249229.13 (true) to 287866.93 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

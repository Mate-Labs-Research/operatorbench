# Solution note: d1012_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi10_new_customers`: 1710
- `hi10_avg_basket`: 141.09
- `hi10_discount_total`: 29154.42
- `hi10_repeat_60d_pct`: 16.78
- `start25_new_customers`: 1325
- `start25_avg_basket`: 155.25
- `start25_discount_total`: 35258.5
- `start25_repeat_60d_pct`: 16.75

## What moves the answer

- **addon** moves `hi10_avg_basket` from 141.09 (true) to 141.98 (if believed), `hi10_discount_total` from 29154.42 (true) to 29204.66 (if believed), `start25_avg_basket` from 155.25 (true) to 157.49 (if believed), `start25_discount_total` from 35258.5 (true) to 35443.75 (if believed)
  Orders in this store that carry it (first 12): #4418, #5395, #5757, #5907, #8036, #8722, #11983, #12555, #12686, #13328, #13588, #14698
- **store_time** moves `hi10_new_customers` from 1710 (true) to 1714 (if believed), `hi10_avg_basket` from 141.09 (true) to 140.69 (if believed), `hi10_discount_total` from 29154.42 (true) to 29200.35 (if believed), `hi10_repeat_60d_pct` from 16.78 (true) to 16.8 (if believed), `start25_new_customers` from 1325 (true) to 1322 (if believed), `start25_avg_basket` from 155.25 (true) to 155.43 (if believed), `start25_discount_total` from 35258.5 (true) to 35183.5 (if believed), `start25_repeat_60d_pct` from 16.75 (true) to 16.72 (if believed)
- **cancel_refund** moves `hi10_new_customers` from 1710 (true) to 1709 (if believed), `hi10_avg_basket` from 141.09 (true) to 141.02 (if believed), `hi10_discount_total` from 29154.42 (true) to 29124.32 (if believed), `hi10_repeat_60d_pct` from 16.78 (true) to 16.79 (if believed), `start25_new_customers` from 1325 (true) to 1326 (if believed), `start25_avg_basket` from 155.25 (true) to 155.2 (if believed), `start25_discount_total` from 35258.5 (true) to 35283.5 (if believed), `start25_repeat_60d_pct` from 16.75 (true) to 16.74 (if believed)
  Orders in this store that carry it (first 12): #4289, #5638, #7382, #8056, #8668, #11862, #14273, #14307, #18138, #18878, #18893, #18905
- **no_feed** moves `hi10_new_customers` from 1710 (true) to 1690 (if believed), `hi10_avg_basket` from 141.09 (true) to 140.79 (if believed), `hi10_discount_total` from 29154.42 (true) to 28760.54 (if believed), `hi10_repeat_60d_pct` from 16.78 (true) to 16.45 (if believed), `start25_new_customers` from 1325 (true) to 1315 (if believed), `start25_avg_basket` from 155.25 (true) to 155.3 (if believed), `start25_discount_total` from 35258.5 (true) to 35008.5 (if believed), `start25_repeat_60d_pct` from 16.75 (true) to 16.81 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `hi10_repeat_60d_pct` from 16.78 (true) to 17.19 (if believed), `start25_new_customers` from 1325 (true) to 1323 (if believed), `start25_avg_basket` from 155.25 (true) to 155.23 (if believed), `start25_discount_total` from 35258.5 (true) to 35198.6 (if believed), `start25_repeat_60d_pct` from 16.75 (true) to 17.08 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

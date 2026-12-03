# Solution note: d1031_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `start10_new_customers`: 1572
- `start10_avg_basket`: 286.74
- `start10_discount_total`: 105973.94
- `start10_repeat_60d_pct`: 15.52
- `welcome10_new_customers`: 1419
- `welcome10_avg_basket`: 360.02
- `welcome10_discount_total`: 68984.83
- `welcome10_repeat_60d_pct`: 16.21

## What moves the answer

- **addon** moves `start10_avg_basket` from 286.74 (true) to 288.48 (if believed), `start10_discount_total` from 105973.94 (true) to 106017.14 (if believed), `welcome10_avg_basket` from 360.02 (true) to 361.09 (if believed)
  Orders in this store that carry it (first 3): #8871, #12640, #14852
- **store_time** moves `start10_new_customers` from 1572 (true) to 1571 (if believed), `start10_avg_basket` from 286.74 (true) to 286.82 (if believed), `start10_discount_total` from 105973.94 (true) to 105509.96 (if believed), `start10_repeat_60d_pct` from 15.52 (true) to 15.4 (if believed), `welcome10_new_customers` from 1419 (true) to 1413 (if believed), `welcome10_avg_basket` from 360.02 (true) to 361.2 (if believed), `welcome10_discount_total` from 68984.83 (true) to 68460.1 (if believed), `welcome10_repeat_60d_pct` from 16.21 (true) to 16.28 (if believed)
- **cancel_refund** moves `start10_new_customers` from 1572 (true) to 1573 (if believed), `start10_discount_total` from 105973.94 (true) to 106062.77 (if believed), `start10_repeat_60d_pct` from 15.52 (true) to 15.51 (if believed), `welcome10_new_customers` from 1419 (true) to 1424 (if believed), `welcome10_avg_basket` from 360.02 (true) to 360.5 (if believed), `welcome10_discount_total` from 68984.83 (true) to 69197.48 (if believed), `welcome10_repeat_60d_pct` from 16.21 (true) to 16.15 (if believed)
  Orders in this store that carry it (first 12): #8993, #10011, #10546, #11502, #12888, #13112, #13677, #14908, #15572, #16193, #16738, #19243
- **no_feed** moves `start10_new_customers` from 1572 (true) to 1521 (if believed), `start10_avg_basket` from 286.74 (true) to 287.3 (if believed), `start10_discount_total` from 105973.94 (true) to 103400.76 (if believed), `start10_repeat_60d_pct` from 15.52 (true) to 15.32 (if believed), `welcome10_new_customers` from 1419 (true) to 1396 (if believed), `welcome10_avg_basket` from 360.02 (true) to 361.42 (if believed), `welcome10_discount_total` from 68984.83 (true) to 68128.61 (if believed), `welcome10_repeat_60d_pct` from 16.21 (true) to 15.62 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `start10_repeat_60d_pct` from 15.52 (true) to 16.41 (if believed), `welcome10_new_customers` from 1419 (true) to 1417 (if believed), `welcome10_avg_basket` from 360.02 (true) to 360.14 (if believed), `welcome10_discount_total` from 68984.83 (true) to 68839.53 (if believed), `welcome10_repeat_60d_pct` from 16.21 (true) to 16.8 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

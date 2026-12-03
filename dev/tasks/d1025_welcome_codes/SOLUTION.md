# Solution note: d1025_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `start10_new_customers`: 2585
- `start10_avg_basket`: 58.81
- `start10_discount_total`: 37098.56
- `start10_repeat_60d_pct`: 18.72
- `welcome15_new_customers`: 1069
- `welcome15_avg_basket`: 98.33
- `welcome15_discount_total`: 28157.1
- `welcome15_repeat_60d_pct`: 17.96

## What moves the answer

- **addon** moves `start10_avg_basket` from 58.81 (true) to 59.03 (if believed), `start10_discount_total` from 37098.56 (true) to 37196.86 (if believed), `welcome15_avg_basket` from 98.33 (true) to 98.42 (if believed), `welcome15_discount_total` from 28157.1 (true) to 28171.35 (if believed)
  Orders in this store that carry it (first 11): #11722, #15941, #16038, #20166, #21322, #24135, #25585, #26463, #27213, #27723, #29606
- **store_time** moves `start10_new_customers` from 2585 (true) to 2581 (if believed), `start10_avg_basket` from 58.81 (true) to 58.74 (if believed), `start10_discount_total` from 37098.56 (true) to 37013.96 (if believed), `start10_repeat_60d_pct` from 18.72 (true) to 18.71 (if believed), `welcome15_new_customers` from 1069 (true) to 1066 (if believed), `welcome15_avg_basket` from 98.33 (true) to 98.08 (if believed), `welcome15_discount_total` from 28157.1 (true) to 28100.1 (if believed), `welcome15_repeat_60d_pct` from 17.96 (true) to 18.01 (if believed)
- **cancel_refund** moves `start10_new_customers` from 2585 (true) to 2588 (if believed), `start10_avg_basket` from 58.81 (true) to 58.8 (if believed), `start10_discount_total` from 37098.56 (true) to 37133.66 (if believed), `start10_repeat_60d_pct` from 18.72 (true) to 18.78 (if believed), `welcome15_new_customers` from 1069 (true) to 1073 (if believed), `welcome15_avg_basket` from 98.33 (true) to 98.52 (if believed), `welcome15_discount_total` from 28157.1 (true) to 28303.1 (if believed), `welcome15_repeat_60d_pct` from 17.96 (true) to 18.08 (if believed)
  Orders in this store that carry it (first 12): #8339, #8809, #8896, #9137, #9589, #10011, #10229, #10378, #11213, #11374, #11602, #12088
- **no_feed** moves `start10_new_customers` from 2585 (true) to 2570 (if believed), `start10_avg_basket` from 58.81 (true) to 58.82 (if believed), `start10_discount_total` from 37098.56 (true) to 36880.29 (if believed), `start10_repeat_60d_pct` from 18.72 (true) to 18.52 (if believed), `welcome15_new_customers` from 1069 (true) to 1063 (if believed), `welcome15_avg_basket` from 98.33 (true) to 98.45 (if believed), `welcome15_discount_total` from 28157.1 (true) to 28015.6 (if believed), `welcome15_repeat_60d_pct` from 17.96 (true) to 18.06 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089
- **paid_status** moves `start10_repeat_60d_pct` from 18.72 (true) to 18.84 (if believed), `welcome15_repeat_60d_pct` from 17.96 (true) to 18.24 (if believed)
  Orders in this store that carry it (first 12): #9126, #9683, #9875, #9877, #9941, #10239, #11260, #11386, #11391, #11693, #12196, #12872

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1018_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `join15_new_customers`: 624
- `join15_avg_basket`: 303.64
- `join15_discount_total`: 67799.44
- `join15_repeat_60d_pct`: 21.96
- `newbie10_new_customers`: 609
- `newbie10_avg_basket`: 409.84
- `newbie10_discount_total`: 43309.87
- `newbie10_repeat_60d_pct`: 18.88

## What moves the answer

- **addon** moves `join15_avg_basket` from 303.64 (true) to 303.9 (if believed), `newbie10_avg_basket` from 409.84 (true) to 410.26 (if believed)
- **store_time** moves `join15_new_customers` from 624 (true) to 627 (if believed), `join15_avg_basket` from 303.64 (true) to 302.74 (if believed), `join15_discount_total` from 67799.44 (true) to 67998.04 (if believed), `join15_repeat_60d_pct` from 21.96 (true) to 21.85 (if believed)
- **cancel_refund** moves `newbie10_new_customers` from 609 (true) to 610 (if believed), `newbie10_avg_basket` from 409.84 (true) to 409.28 (if believed), `newbie10_discount_total` from 43309.87 (true) to 43333.52 (if believed), `newbie10_repeat_60d_pct` from 18.88 (true) to 19.02 (if believed)
  Orders in this store that carry it (first 8): #5079, #5957, #6786, #7407, #8932, #9711, #11936, #12141
- **no_feed** moves `join15_new_customers` from 624 (true) to 606 (if believed), `join15_avg_basket` from 303.64 (true) to 306.1 (if believed), `join15_discount_total` from 67799.44 (true) to 66360.02 (if believed), `join15_repeat_60d_pct` from 21.96 (true) to 20.46 (if believed), `newbie10_new_customers` from 609 (true) to 589 (if believed), `newbie10_avg_basket` from 409.84 (true) to 408.99 (if believed), `newbie10_discount_total` from 43309.87 (true) to 42199.75 (if believed), `newbie10_repeat_60d_pct` from 18.88 (true) to 18.51 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `join15_repeat_60d_pct` from 21.96 (true) to 22.44 (if believed), `newbie10_repeat_60d_pct` from 18.88 (true) to 19.7 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

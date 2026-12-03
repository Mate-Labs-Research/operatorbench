# Solution note: d1026_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hi15_new_customers`: 625
- `hi15_avg_basket`: 169.71
- `hi15_discount_total`: 34585.59
- `hi15_repeat_60d_pct`: 27.2
- `newbie15_new_customers`: 486
- `newbie15_avg_basket`: 233.83
- `newbie15_discount_total`: 22042.97
- `newbie15_repeat_60d_pct`: 25.93

## What moves the answer

- **addon** moves `hi15_avg_basket` from 169.71 (true) to 176.89 (if believed), `hi15_discount_total` from 34585.59 (true) to 34791.35 (if believed), `newbie15_avg_basket` from 233.83 (true) to 240.86 (if believed), `newbie15_discount_total` from 22042.97 (true) to 22072.57 (if believed)
  Orders in this store that carry it (first 12): MS-7608, MS-8260, MS-8650, MS-9153, MS-9807, MS-10255, MS-11283, MS-11974, MS-12614, MS-13601, MS-14430, MS-14638
- **store_time** moves `hi15_new_customers` from 625 (true) to 624 (if believed), `hi15_avg_basket` from 169.71 (true) to 169.87 (if believed), `hi15_discount_total` from 34585.59 (true) to 34563.97 (if believed), `hi15_repeat_60d_pct` from 27.2 (true) to 27.24 (if believed), `newbie15_new_customers` from 486 (true) to 485 (if believed), `newbie15_avg_basket` from 233.83 (true) to 233.93 (if believed), `newbie15_discount_total` from 22042.97 (true) to 22005.77 (if believed), `newbie15_repeat_60d_pct` from 25.93 (true) to 25.98 (if believed)
- **paid_status** moves `hi15_repeat_60d_pct` from 27.2 (true) to 27.36 (if believed)
  Orders in this store that carry it (first 12): MS-7285, MS-7584, MS-7874, MS-7879, MS-7938, MS-7994, MS-8026, MS-8418, MS-8763, MS-8822, MS-8833, MS-8894

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

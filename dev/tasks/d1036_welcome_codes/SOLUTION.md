# Solution note: d1036_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello15_new_customers`: 1816
- `hello15_avg_basket`: 94.69
- `hello15_discount_total`: 53461.07
- `hello15_repeat_60d_pct`: 20.81
- `start20_new_customers`: 1065
- `start20_avg_basket`: 144.51
- `start20_discount_total`: 40447.97
- `start20_repeat_60d_pct`: 19.25

## What moves the answer

- **addon** moves `hello15_avg_basket` from 94.69 (true) to 97.18 (if believed), `start20_avg_basket` from 144.51 (true) to 147.9 (if believed)
  Orders in this store that carry it (first 12): CC5364, CC9438, CC10044, CC16016, CC21620, CC25896, CC26040, CC26282, CC26337, CC26371, CC26372, CC26442
- **store_time** moves `hello15_new_customers` from 1816 (true) to 1813 (if believed), `hello15_avg_basket` from 94.69 (true) to 94.83 (if believed), `hello15_discount_total` from 53461.07 (true) to 53456.12 (if believed), `hello15_repeat_60d_pct` from 20.81 (true) to 20.9 (if believed), `start20_new_customers` from 1065 (true) to 1059 (if believed), `start20_avg_basket` from 144.51 (true) to 144.38 (if believed), `start20_discount_total` from 40447.97 (true) to 40327.97 (if believed), `start20_repeat_60d_pct` from 19.25 (true) to 19.26 (if believed)
- **no_feed** moves `hello15_new_customers` from 1816 (true) to 1814 (if believed), `hello15_avg_basket` from 94.69 (true) to 94.71 (if believed), `hello15_discount_total` from 53461.07 (true) to 53394.72 (if believed), `hello15_repeat_60d_pct` from 20.81 (true) to 20.84 (if believed)
  Orders in this store that carry it (first 12): CC3692, CC3810, CC4144, CC4171, CC4460, CC4474, CC4496, CC4506, CC4693, CC4717, CC4883, CC5063
- **paid_status** moves `hello15_repeat_60d_pct` from 20.81 (true) to 21.31 (if believed), `start20_repeat_60d_pct` from 19.25 (true) to 19.81 (if believed)
  Orders in this store that carry it (first 12): CC3449, CC4431, CC4476, CC5142, CC5448, CC5912, CC6048, CC6051, CC6924, CC7233, CC7424, CC7497

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1009_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `start20_new_customers`: 746
- `start20_avg_basket`: 59.24
- `start20_discount_total`: 14161.95
- `start20_repeat_60d_pct`: 15.15
- `welcome10_new_customers`: 335
- `welcome10_avg_basket`: 102.06
- `welcome10_discount_total`: 5671.94
- `welcome10_repeat_60d_pct`: 16.12

## What moves the answer

- **addon** moves `start20_avg_basket` from 59.24 (true) to 60.8 (if believed), `start20_discount_total` from 14161.95 (true) to 14267.3 (if believed), `welcome10_avg_basket` from 102.06 (true) to 103.32 (if believed), `welcome10_discount_total` from 5671.94 (true) to 5685.94 (if believed)
  Orders in this store that carry it (first 12): CG9295-D2C, CG9951-D2C, CG10661-D2C, CG10738-D2C, CG10922-D2C, CG11066-D2C, CG11819-D2C, CG13220-D2C, CG15183-D2C, CG16136-D2C, CG16153-D2C, CG16469-D2C
- **store_time** moves `start20_avg_basket` from 59.24 (true) to 59.23 (if believed), `start20_discount_total` from 14161.95 (true) to 14160.15 (if believed), `welcome10_new_customers` from 335 (true) to 334 (if believed), `welcome10_avg_basket` from 102.06 (true) to 102.1 (if believed), `welcome10_discount_total` from 5671.94 (true) to 5661.94 (if believed), `welcome10_repeat_60d_pct` from 16.12 (true) to 16.17 (if believed)
- **cancel_refund** moves `start20_new_customers` from 746 (true) to 747 (if believed), `start20_avg_basket` from 59.24 (true) to 59.48 (if believed), `start20_discount_total` from 14161.95 (true) to 14221.35 (if believed), `start20_repeat_60d_pct` from 15.15 (true) to 15.26 (if believed)
  Orders in this store that carry it (first 5): CG15769-D2C, CG20457-D2C, CG21127-D2C, CG22607-D2C, CG23272-D2C
- **paid_status** moves `start20_repeat_60d_pct` from 15.15 (true) to 15.28 (if believed)
  Orders in this store that carry it (first 12): CG8089-D2C, CG8114-D2C, CG8199-D2C, CG8232-D2C, CG8243-D2C, CG8265-D2C, CG8572-D2C, CG8576-D2C, CG8716-D2C, CG8738-D2C, CG8817-D2C, CG8831-D2C

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

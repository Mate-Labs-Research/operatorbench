# Solution note: d1040_welcome_codes

Family: welcome_codes (customers). Draw: adversarial.

## Answer

- `hello15_new_customers`: 16
- `hello15_avg_basket`: 50.93
- `hello15_discount_total`: 150.21
- `hello15_repeat_60d_pct`: 18.75
- `first15_new_customers`: 6
- `first15_avg_basket`: 106.88
- `first15_discount_total`: 110.8
- `first15_repeat_60d_pct`: 0.0

## What moves the answer

No record mechanism moves any field in this task: the records can be taken at face value (a control task).

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

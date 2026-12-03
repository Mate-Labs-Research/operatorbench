# Solution note: d1036_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 35
- `disputes_lost`: 11
- `lost_cost`: 1706.49
- `disputes_still_open`: 22
- `still_open_amount`: 2619.27
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 296.38

## What moves the answer

- **store_time** moves `disputes_opened` from 35 (true) to 36 (if believed)
- **dispute_fee** moves `lost_cost` from 1706.49 (true) to 1541.49 (if believed), `refunded_before_dispute_cost` from 296.38 (true) to 266.38 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

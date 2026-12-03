# Solution note: d1006_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 5
- `disputes_lost`: 1
- `lost_cost`: 42.67
- `disputes_still_open`: 1
- `still_open_amount`: 36.61
- `refunded_before_dispute`: 0
- `refunded_before_dispute_cost`: 0.0

## What moves the answer

- **dispute_fee** moves `lost_cost` from 42.67 (true) to 27.67 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

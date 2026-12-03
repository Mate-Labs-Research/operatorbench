# Solution note: d1021_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 22
- `disputes_lost`: 19
- `lost_cost`: 1887.24
- `disputes_still_open`: 1
- `still_open_amount`: 111.08
- `refunded_before_dispute`: 0
- `refunded_before_dispute_cost`: 0.0

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1887.24 (true) to 1602.24 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

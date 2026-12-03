# Solution note: d1022_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 25
- `disputes_lost`: 17
- `lost_cost`: 1035.93
- `disputes_still_open`: 1
- `still_open_amount`: 76.82
- `refunded_before_dispute`: 0
- `refunded_before_dispute_cost`: 0.0

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1035.93 (true) to 780.93 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

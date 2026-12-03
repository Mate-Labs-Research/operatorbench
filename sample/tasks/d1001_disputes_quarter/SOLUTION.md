# Solution note: d1001_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 52
- `disputes_lost`: 39
- `lost_cost`: 7897.53
- `disputes_still_open`: 2
- `still_open_amount`: 133.91
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 615.93

## What moves the answer

- **dispute_fee** moves `lost_cost` from 7897.53 (true) to 7312.53 (if believed), `refunded_before_dispute_cost` from 615.93 (true) to 585.93 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

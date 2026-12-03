# Solution note: d1004_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 15
- `disputes_lost`: 8
- `lost_cost`: 398.44
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 1
- `refunded_before_dispute_cost`: 33.57

## What moves the answer

- **dispute_fee** moves `lost_cost` from 398.44 (true) to 278.44 (if believed), `refunded_before_dispute_cost` from 33.57 (true) to 18.57 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

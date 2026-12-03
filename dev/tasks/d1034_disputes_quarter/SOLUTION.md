# Solution note: d1034_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 18
- `disputes_lost`: 7
- `lost_cost`: 1161.85
- `disputes_still_open`: 7
- `still_open_amount`: 1128.47
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 259.52

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1161.85 (true) to 1056.85 (if believed), `refunded_before_dispute_cost` from 259.52 (true) to 229.52 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

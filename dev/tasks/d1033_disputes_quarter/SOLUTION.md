# Solution note: d1033_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 21
- `disputes_lost`: 8
- `lost_cost`: 1503.69
- `disputes_still_open`: 11
- `still_open_amount`: 1709.5
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 375.99

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1503.69 (true) to 1383.69 (if believed), `refunded_before_dispute_cost` from 375.99 (true) to 330.99 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

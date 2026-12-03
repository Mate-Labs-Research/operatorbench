# Solution note: d1038_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 25
- `disputes_lost`: 6
- `lost_cost`: 438.66
- `disputes_still_open`: 17
- `still_open_amount`: 885.92
- `refunded_before_dispute`: 11
- `refunded_before_dispute_cost`: 1441.8

## What moves the answer

- **dispute_fee** moves `lost_cost` from 438.66 (true) to 348.66 (if believed), `refunded_before_dispute_cost` from 1441.8 (true) to 1276.8 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

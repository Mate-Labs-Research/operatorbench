# Solution note: d1026_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 29
- `disputes_lost`: 9
- `lost_cost`: 2364.99
- `disputes_still_open`: 17
- `still_open_amount`: 3781.42
- `refunded_before_dispute`: 1
- `refunded_before_dispute_cost`: 662.07

## What moves the answer

- **dispute_fee** moves `lost_cost` from 2364.99 (true) to 2229.99 (if believed), `refunded_before_dispute_cost` from 662.07 (true) to 647.07 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1039_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 42
- `disputes_lost`: 8
- `lost_cost`: 656.14
- `disputes_still_open`: 32
- `still_open_amount`: 1869.0
- `refunded_before_dispute`: 11
- `refunded_before_dispute_cost`: 1342.49

## What moves the answer

- **dispute_fee** moves `lost_cost` from 656.14 (true) to 536.14 (if believed), `refunded_before_dispute_cost` from 1342.49 (true) to 1177.49 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

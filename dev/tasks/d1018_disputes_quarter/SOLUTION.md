# Solution note: d1018_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 19
- `disputes_lost`: 5
- `lost_cost`: 1633.46
- `disputes_still_open`: 13
- `still_open_amount`: 5320.02
- `refunded_before_dispute`: 4
- `refunded_before_dispute_cost`: 1040.51

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1633.46 (true) to 1558.46 (if believed), `refunded_before_dispute_cost` from 1040.51 (true) to 980.51 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1017_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 37
- `disputes_lost`: 5
- `lost_cost`: 1840.63
- `disputes_still_open`: 27
- `still_open_amount`: 17077.48
- `refunded_before_dispute`: 6
- `refunded_before_dispute_cost`: 8337.86

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1840.63 (true) to 1765.63 (if believed), `refunded_before_dispute_cost` from 8337.86 (true) to 8247.86 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

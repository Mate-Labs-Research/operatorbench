# Solution note: d1012_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 18
- `disputes_lost`: 6
- `lost_cost`: 2090.79
- `disputes_still_open`: 11
- `still_open_amount`: 2104.28
- `refunded_before_dispute`: 1
- `refunded_before_dispute_cost`: 734.7

## What moves the answer

- **dispute_fee** moves `lost_cost` from 2090.79 (true) to 2000.79 (if believed), `refunded_before_dispute_cost` from 734.7 (true) to 719.7 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

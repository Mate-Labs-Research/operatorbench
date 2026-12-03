# Solution note: d1005_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 25
- `disputes_lost`: 6
- `lost_cost`: 850.86
- `disputes_still_open`: 18
- `still_open_amount`: 2411.77
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 723.02

## What moves the answer

- **dispute_fee** moves `lost_cost` from 850.86 (true) to 760.86 (if believed), `refunded_before_dispute_cost` from 723.02 (true) to 678.02 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

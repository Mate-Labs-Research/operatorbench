# Solution note: d1027_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 10
- `disputes_lost`: 1
- `lost_cost`: 117.66
- `disputes_still_open`: 8
- `still_open_amount`: 613.0
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 399.02

## What moves the answer

- **dispute_fee** moves `lost_cost` from 117.66 (true) to 102.66 (if believed), `refunded_before_dispute_cost` from 399.02 (true) to 354.02 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

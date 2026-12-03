# Solution note: d1011_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 42
- `disputes_lost`: 33
- `lost_cost`: 3063.9
- `disputes_still_open`: 1
- `still_open_amount`: 41.11
- `refunded_before_dispute`: 14
- `refunded_before_dispute_cost`: 1592.39

## What moves the answer

- **dispute_fee** moves `lost_cost` from 3063.9 (true) to 2568.9 (if believed), `refunded_before_dispute_cost` from 1592.39 (true) to 1382.39 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1024_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 10
- `disputes_lost`: 5
- `lost_cost`: 780.22
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 488.69

## What moves the answer

- **dispute_fee** moves `lost_cost` from 780.22 (true) to 705.22 (if believed), `refunded_before_dispute_cost` from 488.69 (true) to 458.69 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

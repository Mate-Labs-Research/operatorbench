# Solution note: d1014_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 38
- `disputes_lost`: 24
- `lost_cost`: 4558.1
- `disputes_still_open`: 1
- `still_open_amount`: 145.74
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 1884.62

## What moves the answer

- **dispute_fee** moves `lost_cost` from 4558.1 (true) to 4198.1 (if believed), `refunded_before_dispute_cost` from 1884.62 (true) to 1839.62 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

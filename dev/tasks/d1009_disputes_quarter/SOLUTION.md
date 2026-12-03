# Solution note: d1009_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 43
- `disputes_lost`: 33
- `lost_cost`: 3083.41
- `disputes_still_open`: 1
- `still_open_amount`: 51.0
- `refunded_before_dispute`: 1
- `refunded_before_dispute_cost`: 34.7

## What moves the answer

- **dispute_fee** moves `lost_cost` from 3083.41 (true) to 2588.41 (if believed), `refunded_before_dispute_cost` from 34.7 (true) to 19.7 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

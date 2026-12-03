# Solution note: d1008_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 28
- `disputes_lost`: 19
- `lost_cost`: 3426.81
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 16
- `refunded_before_dispute_cost`: 3421.54

## What moves the answer

- **dispute_fee** moves `lost_cost` from 3426.81 (true) to 3141.81 (if believed), `refunded_before_dispute_cost` from 3421.54 (true) to 3181.54 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

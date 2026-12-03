# Solution note: d1016_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 29
- `disputes_lost`: 5
- `lost_cost`: 2976.82
- `disputes_still_open`: 23
- `still_open_amount`: 8112.48
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 344.24

## What moves the answer

- **dispute_fee** moves `lost_cost` from 2976.82 (true) to 2901.82 (if believed), `refunded_before_dispute_cost` from 344.24 (true) to 314.24 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

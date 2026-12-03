# Solution note: d1037_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 51
- `disputes_lost`: 12
- `lost_cost`: 2006.44
- `disputes_still_open`: 35
- `still_open_amount`: 8277.0
- `refunded_before_dispute`: 5
- `refunded_before_dispute_cost`: 868.74

## What moves the answer

- **dispute_fee** moves `lost_cost` from 2006.44 (true) to 1826.44 (if believed), `refunded_before_dispute_cost` from 868.74 (true) to 793.74 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

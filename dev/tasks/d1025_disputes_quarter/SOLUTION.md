# Solution note: d1025_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 28
- `disputes_lost`: 7
- `lost_cost`: 470.54
- `disputes_still_open`: 20
- `still_open_amount`: 1180.11
- `refunded_before_dispute`: 1
- `refunded_before_dispute_cost`: 191.08

## What moves the answer

- **dispute_fee** moves `lost_cost` from 470.54 (true) to 365.54 (if believed), `refunded_before_dispute_cost` from 191.08 (true) to 176.08 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

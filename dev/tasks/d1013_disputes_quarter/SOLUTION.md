# Solution note: d1013_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 14
- `disputes_lost`: 8
- `lost_cost`: 1331.11
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 229.43

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1331.11 (true) to 1211.11 (if believed), `refunded_before_dispute_cost` from 229.43 (true) to 199.43 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

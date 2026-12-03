# Solution note: d1003_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 17
- `disputes_lost`: 5
- `lost_cost`: 409.52
- `disputes_still_open`: 11
- `still_open_amount`: 1076.37
- `refunded_before_dispute`: 9
- `refunded_before_dispute_cost`: 1422.9

## What moves the answer

- **dispute_fee** moves `lost_cost` from 409.52 (true) to 334.52 (if believed), `refunded_before_dispute_cost` from 1422.9 (true) to 1287.9 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

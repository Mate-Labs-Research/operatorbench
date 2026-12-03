# Solution note: d1031_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 29
- `disputes_lost`: 6
- `lost_cost`: 1614.94
- `disputes_still_open`: 21
- `still_open_amount`: 5599.02
- `refunded_before_dispute`: 9
- `refunded_before_dispute_cost`: 4140.26

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1614.94 (true) to 1524.94 (if believed), `refunded_before_dispute_cost` from 4140.26 (true) to 4005.26 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

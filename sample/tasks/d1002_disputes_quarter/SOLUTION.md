# Solution note: d1002_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 48
- `disputes_lost`: 34
- `lost_cost`: 2485.72
- `disputes_still_open`: 1
- `still_open_amount`: 26.13
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 210.7

## What moves the answer

- **store_time** moves `disputes_opened` from 48 (true) to 49 (if believed), `disputes_lost` from 34 (true) to 35 (if believed), `lost_cost` from 2485.72 (true) to 2845.9 (if believed)
- **dispute_fee** moves `lost_cost` from 2485.72 (true) to 1975.72 (if believed), `refunded_before_dispute_cost` from 210.7 (true) to 165.7 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1030_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 44
- `disputes_lost`: 13
- `lost_cost`: 4167.64
- `disputes_still_open`: 24
- `still_open_amount`: 12199.61
- `refunded_before_dispute`: 2
- `refunded_before_dispute_cost`: 1241.9

## What moves the answer

- **swap** moves `refunded_before_dispute` from 2 (true) to 3 (if believed), `refunded_before_dispute_cost` from 1241.9 (true) to 1256.9 (if believed)
  Orders in this store that carry it (first 12): #4566, #4649, #4666, #4705, #4716, #4814, #4846, #4847, #4890, #5162, #5197, #5237
- **dispute_fee** moves `lost_cost` from 4167.64 (true) to 3972.64 (if believed), `refunded_before_dispute_cost` from 1241.9 (true) to 1211.9 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

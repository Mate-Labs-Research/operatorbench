# Solution note: d1020_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 42
- `disputes_lost`: 13
- `lost_cost`: 1915.79
- `disputes_still_open`: 26
- `still_open_amount`: 3230.23
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 742.84

## What moves the answer

- **swap** moves `refunded_before_dispute` from 3 (true) to 4 (if believed), `refunded_before_dispute_cost` from 742.84 (true) to 800.56 (if believed)
  Orders in this store that carry it (first 12): #4100, #4151, #4179, #4191, #4215, #4223, #4351, #4353, #4422, #4448, #4459, #4567
- **dispute_fee** moves `lost_cost` from 1915.79 (true) to 1720.79 (if believed), `refunded_before_dispute_cost` from 742.84 (true) to 697.84 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

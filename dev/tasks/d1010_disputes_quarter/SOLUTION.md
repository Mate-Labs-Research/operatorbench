# Solution note: d1010_disputes_quarter

Family: disputes_quarter (finance). Draw: natural.

## Answer

- `disputes_opened`: 20
- `disputes_lost`: 3
- `lost_cost`: 373.22
- `disputes_still_open`: 14
- `still_open_amount`: 967.43
- `refunded_before_dispute`: 0
- `refunded_before_dispute_cost`: 0.0

## What moves the answer

- **swap** moves `refunded_before_dispute` from 0 (true) to 1 (if believed), `refunded_before_dispute_cost` from 0.0 (true) to 80.95 (if believed)
  Orders in this store that carry it (first 12): JUN4429, JUN4467, JUN4479, JUN4482, JUN4494, JUN4655, JUN4674, JUN4701, JUN4804, JUN4849, JUN4934, JUN5088
- **dispute_fee** moves `lost_cost` from 373.22 (true) to 328.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

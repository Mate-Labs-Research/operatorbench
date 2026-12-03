# Solution note: d1023_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 71
- `disputes_lost`: 49
- `lost_cost`: 5714.42
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 9
- `refunded_before_dispute_cost`: 962.09

## What moves the answer

- **dispute_fee** moves `lost_cost` from 5714.42 (true) to 4979.42 (if believed), `refunded_before_dispute_cost` from 962.09 (true) to 827.09 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

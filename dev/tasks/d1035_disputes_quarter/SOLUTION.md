# Solution note: d1035_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 27
- `disputes_lost`: 6
- `lost_cost`: 8441.59
- `disputes_still_open`: 21
- `still_open_amount`: 29520.88
- `refunded_before_dispute`: 4
- `refunded_before_dispute_cost`: 6680.09

## What moves the answer

- **dispute_fee** moves `lost_cost` from 8441.59 (true) to 8351.59 (if believed), `refunded_before_dispute_cost` from 6680.09 (true) to 6620.09 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

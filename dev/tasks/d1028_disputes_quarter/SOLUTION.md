# Solution note: d1028_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 23
- `disputes_lost`: 6
- `lost_cost`: 1197.76
- `disputes_still_open`: 16
- `still_open_amount`: 1840.33
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 1455.54

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1197.76 (true) to 1107.76 (if believed), `refunded_before_dispute_cost` from 1455.54 (true) to 1410.54 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

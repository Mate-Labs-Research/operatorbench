# Solution note: d1029_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 27
- `disputes_lost`: 20
- `lost_cost`: 3151.92
- `disputes_still_open`: 0
- `still_open_amount`: 0.0
- `refunded_before_dispute`: 9
- `refunded_before_dispute_cost`: 1916.59

## What moves the answer

- **dispute_fee** moves `lost_cost` from 3151.92 (true) to 2851.92 (if believed), `refunded_before_dispute_cost` from 1916.59 (true) to 1781.59 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

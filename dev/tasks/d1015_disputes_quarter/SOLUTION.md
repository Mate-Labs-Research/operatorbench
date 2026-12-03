# Solution note: d1015_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 41
- `disputes_lost`: 11
- `lost_cost`: 1567.66
- `disputes_still_open`: 28
- `still_open_amount`: 1858.29
- `refunded_before_dispute`: 11
- `refunded_before_dispute_cost`: 1337.09

## What moves the answer

- **dispute_fee** moves `lost_cost` from 1567.66 (true) to 1402.66 (if believed), `refunded_before_dispute_cost` from 1337.09 (true) to 1172.09 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

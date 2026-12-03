# Solution note: d1032_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 37
- `disputes_lost`: 13
- `lost_cost`: 1411.06
- `disputes_still_open`: 21
- `still_open_amount`: 1761.06
- `refunded_before_dispute`: 3
- `refunded_before_dispute_cost`: 748.45

## What moves the answer

- **store_time** moves `disputes_opened` from 37 (true) to 38 (if believed), `disputes_lost` from 13 (true) to 14 (if believed), `lost_cost` from 1411.06 (true) to 1488.06 (if believed)
- **dispute_fee** moves `lost_cost` from 1411.06 (true) to 1216.06 (if believed), `refunded_before_dispute_cost` from 748.45 (true) to 703.45 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

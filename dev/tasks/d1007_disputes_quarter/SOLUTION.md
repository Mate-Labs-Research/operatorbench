# Solution note: d1007_disputes_quarter

Family: disputes_quarter (finance). Draw: adversarial.

## Answer

- `disputes_opened`: 30
- `disputes_lost`: 7
- `lost_cost`: 476.13
- `disputes_still_open`: 23
- `still_open_amount`: 2062.8
- `refunded_before_dispute`: 5
- `refunded_before_dispute_cost`: 763.98

## What moves the answer

- **swap** moves `refunded_before_dispute` from 5 (true) to 7 (if believed), `refunded_before_dispute_cost` from 763.98 (true) to 843.74 (if believed)
  Orders in this store that carry it (first 12): #1800, #1863, #1920, #1942, #1949, #1976, #1982, #2077, #2146, #2235, #2318, #2374
- **dispute_fee** moves `lost_cost` from 476.13 (true) to 371.13 (if believed), `refunded_before_dispute_cost` from 763.98 (true) to 688.98 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

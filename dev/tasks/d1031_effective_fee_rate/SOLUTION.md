# Solution note: d1031_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 735936.53
- `processing_fees`: 21993.33
- `effective_rate_pct`: 2.99
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 735936.53 (true) to 729166.3 (if believed), `processing_fees` from 21993.33 (true) to 21794.0 (if believed)
- **payout_sent** moves `card_charges` from 735936.53 (true) to 658960.05 (if believed), `processing_fees` from 21993.33 (true) to 19696.95 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1025_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 216169.58
- `processing_fees`: 7255.16
- `effective_rate_pct`: 3.36
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 216169.58 (true) to 217069.32 (if believed), `processing_fees` from 7255.16 (true) to 7280.94 (if believed), `effective_rate_pct` from 3.36 (true) to 3.35 (if believed)
- **payout_sent** moves `card_charges` from 216169.58 (true) to 209673.51 (if believed), `processing_fees` from 7255.16 (true) to 7031.94 (if believed), `effective_rate_pct` from 3.36 (true) to 3.35 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

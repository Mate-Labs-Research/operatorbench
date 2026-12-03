# Solution note: d1028_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 270593.68
- `processing_fees`: 8480.32
- `effective_rate_pct`: 3.13
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 270593.68 (true) to 271507.15 (if believed), `processing_fees` from 8480.32 (true) to 8508.61 (if believed)
- **payout_sent** moves `card_charges` from 270593.68 (true) to 298985.16 (if believed), `processing_fees` from 8480.32 (true) to 9375.24 (if believed), `effective_rate_pct` from 3.13 (true) to 3.14 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

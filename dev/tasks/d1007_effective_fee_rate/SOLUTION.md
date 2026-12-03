# Solution note: d1007_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 115789.08
- `processing_fees`: 3772.53
- `effective_rate_pct`: 3.26
- `card_charges_shipped_abroad`: 764.84

## What moves the answer

- **store_time** moves `card_charges` from 115789.08 (true) to 115880.18 (if believed), `processing_fees` from 3772.53 (true) to 3775.3 (if believed), `card_charges_shipped_abroad` from 764.84 (true) to 838.79 (if believed)
- **payout_sent** moves `card_charges` from 115789.08 (true) to 109258.29 (if believed), `processing_fees` from 3772.53 (true) to 3559.6 (if believed), `card_charges_shipped_abroad` from 764.84 (true) to 838.79 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

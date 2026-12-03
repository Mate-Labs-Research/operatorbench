# Solution note: d1019_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 5821.87
- `processing_fees`: 179.0
- `effective_rate_pct`: 3.07
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **payout_sent** moves `card_charges` from 5821.87 (true) to 4928.83 (if believed), `processing_fees` from 179.0 (true) to 150.11 (if believed), `effective_rate_pct` from 3.07 (true) to 3.05 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

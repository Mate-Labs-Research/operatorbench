# Solution note: d1027_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 193628.61
- `processing_fees`: 5552.84
- `effective_rate_pct`: 2.87
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 193628.61 (true) to 188849.8 (if believed), `processing_fees` from 5552.84 (true) to 5415.57 (if believed)
- **payout_sent** moves `card_charges` from 193628.61 (true) to 150080.91 (if believed), `processing_fees` from 5552.84 (true) to 4301.35 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1039_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 116654.12
- `processing_fees`: 3945.0
- `effective_rate_pct`: 3.38
- `card_charges_shipped_abroad`: 783.35

## What moves the answer

- **store_time** moves `card_charges` from 116654.12 (true) to 116691.09 (if believed), `processing_fees` from 3945.0 (true) to 3946.08 (if believed)
- **payout_sent** moves `card_charges` from 116654.12 (true) to 99277.25 (if believed), `processing_fees` from 3945.0 (true) to 3353.82 (if believed), `card_charges_shipped_abroad` from 783.35 (true) to 551.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

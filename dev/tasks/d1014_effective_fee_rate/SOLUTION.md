# Solution note: d1014_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 332047.15
- `processing_fees`: 10217.88
- `effective_rate_pct`: 3.08
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 332047.15 (true) to 330740.03 (if believed), `processing_fees` from 10217.88 (true) to 10176.37 (if believed)
- **payout_sent** moves `card_charges` from 332047.15 (true) to 355684.33 (if believed), `processing_fees` from 10217.88 (true) to 10950.12 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

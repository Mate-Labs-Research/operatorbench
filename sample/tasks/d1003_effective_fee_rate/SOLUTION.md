# Solution note: d1003_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 152005.22
- `processing_fees`: 4809.76
- `effective_rate_pct`: 3.16
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 152005.22 (true) to 151648.94 (if believed), `processing_fees` from 4809.76 (true) to 4798.22 (if believed)
- **payout_sent** moves `card_charges` from 152005.22 (true) to 145717.03 (if believed), `processing_fees` from 4809.76 (true) to 4616.43 (if believed), `effective_rate_pct` from 3.16 (true) to 3.17 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

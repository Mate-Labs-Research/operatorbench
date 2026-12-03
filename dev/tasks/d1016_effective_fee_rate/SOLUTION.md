# Solution note: d1016_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 630269.72
- `processing_fees`: 18903.58
- `effective_rate_pct`: 3.0
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 630269.72 (true) to 627647.45 (if believed), `processing_fees` from 18903.58 (true) to 18831.14 (if believed)
- **payout_sent** moves `card_charges` from 630269.72 (true) to 587624.17 (if believed), `processing_fees` from 18903.58 (true) to 17644.33 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

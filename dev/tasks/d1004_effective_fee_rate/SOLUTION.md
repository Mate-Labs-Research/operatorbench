# Solution note: d1004_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 30876.0
- `processing_fees`: 1134.57
- `effective_rate_pct`: 3.67
- `card_charges_shipped_abroad`: 1934.9

## What moves the answer

- **store_time** moves `card_charges` from 30876.0 (true) to 30773.48 (if believed), `processing_fees` from 1134.57 (true) to 1130.71 (if believed)
- **payout_sent** moves `card_charges` from 30876.0 (true) to 28913.64 (if believed), `processing_fees` from 1134.57 (true) to 1059.13 (if believed), `effective_rate_pct` from 3.67 (true) to 3.66 (if believed), `card_charges_shipped_abroad` from 1934.9 (true) to 1551.4 (if believed)
- **order_date** moves `card_charges` from 30876.0 (true) to 30848.0 (if believed), `processing_fees` from 1134.57 (true) to 1133.46 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

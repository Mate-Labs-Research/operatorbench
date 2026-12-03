# Solution note: d1023_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 367860.04
- `processing_fees`: 11928.18
- `effective_rate_pct`: 3.24
- `card_charges_shipped_abroad`: 290.44

## What moves the answer

- **store_time** moves `card_charges` from 367860.04 (true) to 364230.25 (if believed), `processing_fees` from 11928.18 (true) to 11807.6 (if believed)
- **payout_sent** moves `card_charges` from 367860.04 (true) to 372054.65 (if believed), `processing_fees` from 11928.18 (true) to 11990.96 (if believed), `effective_rate_pct` from 3.24 (true) to 3.22 (if believed), `card_charges_shipped_abroad` from 290.44 (true) to 120.03 (if believed)
- **order_date** moves `card_charges` from 367860.04 (true) to 368781.21 (if believed), `processing_fees` from 11928.18 (true) to 11959.4 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

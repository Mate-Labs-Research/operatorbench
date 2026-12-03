# Solution note: d1001_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 366794.5
- `processing_fees`: 11301.51
- `effective_rate_pct`: 3.08
- `card_charges_shipped_abroad`: 971.59

## What moves the answer

- **store_time** moves `card_charges` from 366794.5 (true) to 369157.14 (if believed), `processing_fees` from 11301.51 (true) to 11371.56 (if believed)
- **payout_sent** moves `card_charges` from 366794.5 (true) to 326972.33 (if believed), `processing_fees` from 11301.51 (true) to 10076.11 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1036_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 283774.97
- `processing_fees`: 8909.62
- `effective_rate_pct`: 3.14
- `card_charges_shipped_abroad`: 2636.59

## What moves the answer

- **store_time** moves `card_charges` from 283774.97 (true) to 283831.26 (if believed), `processing_fees` from 8909.62 (true) to 8910.96 (if believed)
- **payout_sent** moves `card_charges` from 283774.97 (true) to 231454.2 (if believed), `processing_fees` from 8909.62 (true) to 7277.24 (if believed), `card_charges_shipped_abroad` from 2636.59 (true) to 2414.52 (if believed)
- **order_date** moves `card_charges` from 283774.97 (true) to 294853.26 (if believed), `processing_fees` from 8909.62 (true) to 9264.67 (if believed), `card_charges_shipped_abroad` from 2636.59 (true) to 2691.73 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

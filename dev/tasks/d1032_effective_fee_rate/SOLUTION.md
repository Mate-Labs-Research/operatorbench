# Solution note: d1032_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 324985.45
- `processing_fees`: 10413.69
- `effective_rate_pct`: 3.2
- `card_charges_shipped_abroad`: 241.82

## What moves the answer

- **store_time** moves `card_charges` from 324985.45 (true) to 325829.22 (if believed), `processing_fees` from 10413.69 (true) to 10440.88 (if believed)
- **payout_sent** moves `card_charges` from 324985.45 (true) to 371530.57 (if believed), `processing_fees` from 10413.69 (true) to 11894.48 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1008_effective_fee_rate

Family: effective_fee_rate (finance). Draw: natural.

## Answer

- `card_charges`: 395453.68
- `processing_fees`: 12154.56
- `effective_rate_pct`: 3.07
- `card_charges_shipped_abroad`: 315.3

## What moves the answer

- **store_time** moves `card_charges` from 395453.68 (true) to 389598.04 (if believed), `processing_fees` from 12154.56 (true) to 11979.61 (if believed)
- **payout_sent** moves `card_charges` from 395453.68 (true) to 411248.41 (if believed), `processing_fees` from 12154.56 (true) to 12641.08 (if believed), `card_charges_shipped_abroad` from 315.3 (true) to 425.25 (if believed)
- **order_date** moves `card_charges` from 395453.68 (true) to 395378.68 (if believed), `processing_fees` from 12154.56 (true) to 12152.08 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

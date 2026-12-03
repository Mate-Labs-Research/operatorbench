# Solution note: d1033_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 307298.42
- `processing_fees`: 10279.22
- `effective_rate_pct`: 3.35
- `card_charges_shipped_abroad`: 58107.47

## What moves the answer

- **store_time** moves `card_charges` from 307298.42 (true) to 307211.26 (if believed), `processing_fees` from 10279.22 (true) to 10276.39 (if believed)
- **payout_sent** moves `card_charges` from 307298.42 (true) to 342751.99 (if believed), `processing_fees` from 10279.22 (true) to 11508.41 (if believed), `effective_rate_pct` from 3.35 (true) to 3.36 (if believed), `card_charges_shipped_abroad` from 58107.47 (true) to 67414.72 (if believed)
- **order_date** moves `card_charges` from 307298.42 (true) to 320911.18 (if believed), `processing_fees` from 10279.22 (true) to 10712.87 (if believed), `effective_rate_pct` from 3.35 (true) to 3.34 (if believed), `card_charges_shipped_abroad` from 58107.47 (true) to 59568.56 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

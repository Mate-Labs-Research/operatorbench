# Solution note: d1018_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 422785.07
- `processing_fees`: 12692.01
- `effective_rate_pct`: 3.0
- `card_charges_shipped_abroad`: 10512.22

## What moves the answer

- **store_time** moves `card_charges` from 422785.07 (true) to 424630.64 (if believed), `processing_fees` from 12692.01 (true) to 12746.15 (if believed)
- **payout_sent** moves `card_charges` from 422785.07 (true) to 447986.83 (if believed), `processing_fees` from 12692.01 (true) to 13451.54 (if believed), `card_charges_shipped_abroad` from 10512.22 (true) to 11724.02 (if believed)
- **order_date** moves `card_charges` from 422785.07 (true) to 422278.24 (if believed), `processing_fees` from 12692.01 (true) to 12677.32 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

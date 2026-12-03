# Solution note: d1026_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 436226.75
- `processing_fees`: 13296.14
- `effective_rate_pct`: 3.05
- `card_charges_shipped_abroad`: 146.35

## What moves the answer

- **store_time** moves `card_charges` from 436226.75 (true) to 436902.21 (if believed), `processing_fees` from 13296.14 (true) to 13315.45 (if believed)
- **payout_sent** moves `card_charges` from 436226.75 (true) to 496816.99 (if believed), `processing_fees` from 13296.14 (true) to 15138.82 (if believed), `card_charges_shipped_abroad` from 146.35 (true) to 79.47 (if believed)
- **order_date** moves `card_charges` from 436226.75 (true) to 436111.8 (if believed), `processing_fees` from 13296.14 (true) to 13292.51 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

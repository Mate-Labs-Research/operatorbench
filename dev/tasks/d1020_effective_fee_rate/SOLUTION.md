# Solution note: d1020_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 304544.48
- `processing_fees`: 9612.75
- `effective_rate_pct`: 3.16
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 304544.48 (true) to 304183.38 (if believed), `processing_fees` from 9612.75 (true) to 9603.78 (if believed)
- **payout_sent** moves `card_charges` from 304544.48 (true) to 280927.11 (if believed), `processing_fees` from 9612.75 (true) to 8851.96 (if believed), `effective_rate_pct` from 3.16 (true) to 3.15 (if believed)
- **order_date** moves `card_charges` from 304544.48 (true) to 304607.7 (if believed), `processing_fees` from 9612.75 (true) to 9615.18 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

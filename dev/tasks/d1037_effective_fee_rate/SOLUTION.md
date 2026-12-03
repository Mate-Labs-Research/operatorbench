# Solution note: d1037_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 510173.39
- `processing_fees`: 15612.98
- `effective_rate_pct`: 3.06
- `card_charges_shipped_abroad`: 1492.23

## What moves the answer

- **store_time** moves `card_charges` from 510173.39 (true) to 511727.15 (if believed), `processing_fees` from 15612.98 (true) to 15662.23 (if believed)
- **payout_sent** moves `card_charges` from 510173.39 (true) to 505692.49 (if believed), `processing_fees` from 15612.98 (true) to 15459.81 (if believed), `card_charges_shipped_abroad` from 1492.23 (true) to 1118.85 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

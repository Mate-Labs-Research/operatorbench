# Solution note: d1006_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 36403.23
- `processing_fees`: 1143.79
- `effective_rate_pct`: 3.14
- `card_charges_shipped_abroad`: 73.04

## What moves the answer

- **store_time** moves `card_charges` from 36403.23 (true) to 36608.07 (if believed), `processing_fees` from 1143.79 (true) to 1150.33 (if believed)
- **payout_sent** moves `card_charges` from 36403.23 (true) to 35499.94 (if believed), `processing_fees` from 1143.79 (true) to 1112.53 (if believed), `effective_rate_pct` from 3.14 (true) to 3.13 (if believed)
- **order_date** moves `card_charges` from 36403.23 (true) to 36366.18 (if believed), `processing_fees` from 1143.79 (true) to 1143.01 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

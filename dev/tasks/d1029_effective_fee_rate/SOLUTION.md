# Solution note: d1029_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 273701.89
- `processing_fees`: 8808.35
- `effective_rate_pct`: 3.22
- `card_charges_shipped_abroad`: 888.26

## What moves the answer

- **store_time** moves `card_charges` from 273701.89 (true) to 270550.14 (if believed), `processing_fees` from 8808.35 (true) to 8706.49 (if believed)
- **payout_sent** moves `card_charges` from 273701.89 (true) to 224180.6 (if believed), `processing_fees` from 8808.35 (true) to 7201.23 (if believed), `effective_rate_pct` from 3.22 (true) to 3.21 (if believed), `card_charges_shipped_abroad` from 888.26 (true) to 974.89 (if believed)
- **order_date** moves `card_charges` from 273701.89 (true) to 277545.31 (if believed), `processing_fees` from 8808.35 (true) to 8941.09 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1022_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 74114.19
- `processing_fees`: 2732.11
- `effective_rate_pct`: 3.69
- `card_charges_shipped_abroad`: 55.62

## What moves the answer

- **store_time** moves `card_charges` from 74114.19 (true) to 74094.31 (if believed), `processing_fees` from 2732.11 (true) to 2731.23 (if believed)
- **payout_sent** moves `card_charges` from 74114.19 (true) to 64049.43 (if believed), `processing_fees` from 2732.11 (true) to 2340.34 (if believed), `effective_rate_pct` from 3.69 (true) to 3.65 (if believed), `card_charges_shipped_abroad` from 55.62 (true) to 30.95 (if believed)
- **order_date** moves `card_charges` from 74114.19 (true) to 71851.17 (if believed), `processing_fees` from 2732.11 (true) to 2655.09 (if believed), `effective_rate_pct` from 3.69 (true) to 3.7 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

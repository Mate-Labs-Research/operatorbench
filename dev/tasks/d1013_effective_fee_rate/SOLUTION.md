# Solution note: d1013_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 94794.8
- `processing_fees`: 2906.42
- `effective_rate_pct`: 3.07
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **payout_sent** moves `card_charges` from 94794.8 (true) to 83705.34 (if believed), `processing_fees` from 2906.42 (true) to 2574.56 (if believed), `effective_rate_pct` from 3.07 (true) to 3.08 (if believed)
- **order_date** moves `card_charges` from 94794.8 (true) to 97735.33 (if believed), `processing_fees` from 2906.42 (true) to 2997.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

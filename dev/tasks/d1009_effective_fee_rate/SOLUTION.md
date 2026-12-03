# Solution note: d1009_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 128894.85
- `processing_fees`: 4243.61
- `effective_rate_pct`: 3.29
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 128894.85 (true) to 128814.32 (if believed), `processing_fees` from 4243.61 (true) to 4241.28 (if believed)
- **payout_sent** moves `card_charges` from 128894.85 (true) to 141543.16 (if believed), `processing_fees` from 4243.61 (true) to 4666.56 (if believed), `effective_rate_pct` from 3.29 (true) to 3.3 (if believed)
- **order_date** moves `card_charges` from 128894.85 (true) to 129122.46 (if believed), `processing_fees` from 4243.61 (true) to 4251.43 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

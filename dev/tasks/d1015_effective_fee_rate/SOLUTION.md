# Solution note: d1015_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 135460.1
- `processing_fees`: 4437.03
- `effective_rate_pct`: 3.28
- `card_charges_shipped_abroad`: 1145.6

## What moves the answer

- **store_time** moves `card_charges` from 135460.1 (true) to 138228.9 (if believed), `processing_fees` from 4437.03 (true) to 4517.33 (if believed), `effective_rate_pct` from 3.28 (true) to 3.27 (if believed)
- **payout_sent** moves `card_charges` from 135460.1 (true) to 129808.09 (if believed), `processing_fees` from 4437.03 (true) to 4238.33 (if believed), `effective_rate_pct` from 3.28 (true) to 3.27 (if believed)
- **order_date** moves `card_charges` from 135460.1 (true) to 135552.31 (if believed), `processing_fees` from 4437.03 (true) to 4440.89 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

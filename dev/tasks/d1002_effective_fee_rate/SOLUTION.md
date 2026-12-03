# Solution note: d1002_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 69346.31
- `processing_fees`: 2389.58
- `effective_rate_pct`: 3.45
- `card_charges_shipped_abroad`: 2057.8

## What moves the answer

- **store_time** moves `card_charges` from 69346.31 (true) to 69871.67 (if believed), `processing_fees` from 2389.58 (true) to 2405.4 (if believed), `effective_rate_pct` from 3.45 (true) to 3.44 (if believed)
- **payout_sent** moves `card_charges` from 69346.31 (true) to 63168.64 (if believed), `processing_fees` from 2389.58 (true) to 2165.34 (if believed), `effective_rate_pct` from 3.45 (true) to 3.43 (if believed), `card_charges_shipped_abroad` from 2057.8 (true) to 1804.41 (if believed)
- **order_date** moves `card_charges` from 69346.31 (true) to 69266.75 (if believed), `processing_fees` from 2389.58 (true) to 2386.97 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

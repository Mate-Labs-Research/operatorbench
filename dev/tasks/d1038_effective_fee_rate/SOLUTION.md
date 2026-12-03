# Solution note: d1038_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 171366.87
- `processing_fees`: 5812.01
- `effective_rate_pct`: 3.39
- `card_charges_shipped_abroad`: 5677.39

## What moves the answer

- **store_time** moves `card_charges` from 171366.87 (true) to 170270.72 (if believed), `processing_fees` from 5812.01 (true) to 5775.94 (if believed)
- **payout_sent** moves `card_charges` from 171366.87 (true) to 157982.58 (if believed), `processing_fees` from 5812.01 (true) to 5351.79 (if believed), `card_charges_shipped_abroad` from 5677.39 (true) to 4305.7 (if believed)
- **order_date** moves `card_charges` from 171366.87 (true) to 171212.18 (if believed), `processing_fees` from 5812.01 (true) to 5807.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

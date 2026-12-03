# Solution note: d1012_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 320258.48
- `processing_fees`: 9894.58
- `effective_rate_pct`: 3.09
- `card_charges_shipped_abroad`: 17666.69

## What moves the answer

- **store_time** moves `card_charges` from 320258.48 (true) to 322251.03 (if believed), `processing_fees` from 9894.58 (true) to 9948.3 (if believed), `card_charges_shipped_abroad` from 17666.69 (true) to 17020.15 (if believed)
- **payout_sent** moves `card_charges` from 320258.48 (true) to 307663.3 (if believed), `processing_fees` from 9894.58 (true) to 9495.68 (if believed), `card_charges_shipped_abroad` from 17666.69 (true) to 17350.93 (if believed)
- **order_date** moves `card_charges` from 320258.48 (true) to 318975.35 (if believed), `processing_fees` from 9894.58 (true) to 9855.56 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

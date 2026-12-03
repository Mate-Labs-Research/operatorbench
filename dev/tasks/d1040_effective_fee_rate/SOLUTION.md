# Solution note: d1040_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 29863.09
- `processing_fees`: 954.87
- `effective_rate_pct`: 3.2
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 29863.09 (true) to 30417.73 (if believed), `processing_fees` from 954.87 (true) to 971.84 (if believed), `effective_rate_pct` from 3.2 (true) to 3.19 (if believed)
- **payout_sent** moves `card_charges` from 29863.09 (true) to 28753.24 (if believed), `processing_fees` from 954.87 (true) to 918.44 (if believed), `effective_rate_pct` from 3.2 (true) to 3.19 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

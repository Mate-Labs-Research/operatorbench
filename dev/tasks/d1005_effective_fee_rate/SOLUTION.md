# Solution note: d1005_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 396341.52
- `processing_fees`: 12375.17
- `effective_rate_pct`: 3.12
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 396341.52 (true) to 394720.22 (if believed), `processing_fees` from 12375.17 (true) to 12325.19 (if believed)
- **payout_sent** moves `card_charges` from 396341.52 (true) to 416369.26 (if believed), `processing_fees` from 12375.17 (true) to 12996.52 (if believed)
- **order_date** moves `card_charges` from 396341.52 (true) to 394845.36 (if believed), `processing_fees` from 12375.17 (true) to 12330.88 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

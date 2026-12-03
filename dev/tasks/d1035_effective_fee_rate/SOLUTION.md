# Solution note: d1035_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 3173098.23
- `processing_fees`: 92731.82
- `effective_rate_pct`: 2.92
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **payout_sent** moves `card_charges` from 3173098.23 (true) to 3272758.63 (if believed), `processing_fees` from 92731.82 (true) to 95652.21 (if believed)
- **order_date** moves `card_charges` from 3173098.23 (true) to 3154643.73 (if believed), `processing_fees` from 92731.82 (true) to 92196.61 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

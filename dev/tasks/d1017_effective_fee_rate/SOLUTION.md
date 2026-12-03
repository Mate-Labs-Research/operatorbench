# Solution note: d1017_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 2453084.57
- `processing_fees`: 72170.86
- `effective_rate_pct`: 2.94
- `card_charges_shipped_abroad`: 0.0

## What moves the answer

- **store_time** moves `card_charges` from 2453084.57 (true) to 2444723.34 (if believed), `processing_fees` from 72170.86 (true) to 71928.41 (if believed)
- **payout_sent** moves `card_charges` from 2453084.57 (true) to 2247996.0 (if believed), `processing_fees` from 72170.86 (true) to 66163.73 (if believed)
- **order_date** moves `card_charges` from 2453084.57 (true) to 2447871.0 (if believed), `processing_fees` from 72170.86 (true) to 72019.37 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

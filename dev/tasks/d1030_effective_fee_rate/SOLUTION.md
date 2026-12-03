# Solution note: d1030_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 987145.31
- `processing_fees`: 29325.76
- `effective_rate_pct`: 2.97
- `card_charges_shipped_abroad`: 7309.87

## What moves the answer

- **store_time** moves `card_charges` from 987145.31 (true) to 984721.41 (if believed), `processing_fees` from 29325.76 (true) to 29256.96 (if believed)
- **payout_sent** moves `card_charges` from 987145.31 (true) to 1079760.73 (if believed), `processing_fees` from 29325.76 (true) to 32084.75 (if believed), `card_charges_shipped_abroad` from 7309.87 (true) to 7904.86 (if believed)
- **order_date** moves `card_charges` from 987145.31 (true) to 987102.37 (if believed), `processing_fees` from 29325.76 (true) to 29324.21 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1011_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 149698.99
- `processing_fees`: 5017.02
- `effective_rate_pct`: 3.35
- `card_charges_shipped_abroad`: 7749.82

## What moves the answer

- **store_time** moves `card_charges` from 149698.99 (true) to 149881.74 (if believed), `processing_fees` from 5017.02 (true) to 5022.41 (if believed), `card_charges_shipped_abroad` from 7749.82 (true) to 7768.53 (if believed)
- **payout_sent** moves `card_charges` from 149698.99 (true) to 155176.54 (if believed), `processing_fees` from 5017.02 (true) to 5195.97 (if believed), `card_charges_shipped_abroad` from 7749.82 (true) to 7128.64 (if believed)
- **order_date** moves `card_charges` from 149698.99 (true) to 149646.27 (if believed), `processing_fees` from 5017.02 (true) to 5014.89 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

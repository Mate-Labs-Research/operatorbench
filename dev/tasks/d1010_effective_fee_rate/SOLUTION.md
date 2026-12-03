# Solution note: d1010_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 101369.6
- `processing_fees`: 3530.26
- `effective_rate_pct`: 3.48
- `card_charges_shipped_abroad`: 24509.26

## What moves the answer

- **store_time** moves `card_charges` from 101369.6 (true) to 99749.98 (if believed), `processing_fees` from 3530.26 (true) to 3476.29 (if believed), `effective_rate_pct` from 3.48 (true) to 3.49 (if believed), `card_charges_shipped_abroad` from 24509.26 (true) to 24109.41 (if believed)
- **payout_sent** moves `card_charges` from 101369.6 (true) to 96891.43 (if believed), `processing_fees` from 3530.26 (true) to 3381.84 (if believed), `effective_rate_pct` from 3.48 (true) to 3.49 (if believed), `card_charges_shipped_abroad` from 24509.26 (true) to 23673.66 (if believed)
- **order_date** moves `card_charges` from 101369.6 (true) to 101326.14 (if believed), `processing_fees` from 3530.26 (true) to 3528.7 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

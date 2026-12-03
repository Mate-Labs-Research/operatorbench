# Solution note: d1041_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 172302.58
- `processing_fees`: 5733.16
- `effective_rate_pct`: 3.33
- `card_charges_shipped_abroad`: 1048.52

## What moves the answer

- **store_time** moves `card_charges` from 172302.58 (true) to 172343.44 (if believed), `processing_fees` from 5733.16 (true) to 5735.53 (if believed)
- **payout_sent** moves `card_charges` from 172302.58 (true) to 205780.44 (if believed), `processing_fees` from 5733.16 (true) to 6850.59 (if believed), `card_charges_shipped_abroad` from 1048.52 (true) to 1439.74 (if believed)
- **order_date** moves `card_charges` from 172302.58 (true) to 172647.57 (if believed), `processing_fees` from 5733.16 (true) to 5744.98 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

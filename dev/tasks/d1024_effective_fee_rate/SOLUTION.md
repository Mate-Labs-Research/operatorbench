# Solution note: d1024_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 83155.51
- `processing_fees`: 2819.6
- `effective_rate_pct`: 3.39
- `card_charges_shipped_abroad`: 17419.09

## What moves the answer

- **store_time** moves `card_charges` from 83155.51 (true) to 82734.81 (if believed), `processing_fees` from 2819.6 (true) to 2805.52 (if believed), `card_charges_shipped_abroad` from 17419.09 (true) to 17352.06 (if believed)
- **payout_sent** moves `card_charges` from 83155.51 (true) to 92535.39 (if believed), `processing_fees` from 2819.6 (true) to 3142.88 (if believed), `effective_rate_pct` from 3.39 (true) to 3.4 (if believed), `card_charges_shipped_abroad` from 17419.09 (true) to 19307.12 (if believed)
- **order_date** moves `card_charges` from 83155.51 (true) to 83122.64 (if believed), `processing_fees` from 2819.6 (true) to 2818.86 (if believed), `card_charges_shipped_abroad` from 17419.09 (true) to 17503.22 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

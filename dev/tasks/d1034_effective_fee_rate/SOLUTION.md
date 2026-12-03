# Solution note: d1034_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 377293.2
- `processing_fees`: 12035.03
- `effective_rate_pct`: 3.19
- `card_charges_shipped_abroad`: 38861.77

## What moves the answer

- **store_time** moves `card_charges` from 377293.2 (true) to 374471.72 (if believed), `processing_fees` from 12035.03 (true) to 11949.54 (if believed), `card_charges_shipped_abroad` from 38861.77 (true) to 38883.72 (if believed)
- **payout_sent** moves `card_charges` from 377293.2 (true) to 458854.2 (if believed), `processing_fees` from 12035.03 (true) to 14662.45 (if believed), `effective_rate_pct` from 3.19 (true) to 3.2 (if believed), `card_charges_shipped_abroad` from 38861.77 (true) to 48629.58 (if believed)
- **order_date** moves `card_charges` from 377293.2 (true) to 376865.76 (if believed), `processing_fees` from 12035.03 (true) to 12022.33 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

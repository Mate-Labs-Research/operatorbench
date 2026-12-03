# Solution note: d1021_effective_fee_rate

Family: effective_fee_rate (finance). Draw: adversarial.

## Answer

- `card_charges`: 147839.27
- `processing_fees`: 4231.94
- `effective_rate_pct`: 2.86
- `card_charges_shipped_abroad`: 727.89

## What moves the answer

- **store_time** moves `card_charges` from 147839.27 (true) to 148976.59 (if believed), `processing_fees` from 4231.94 (true) to 4263.8 (if believed)
- **payout_sent** moves `card_charges` from 147839.27 (true) to 157577.27 (if believed), `processing_fees` from 4231.94 (true) to 4508.83 (if believed)
- **order_date** moves `card_charges` from 147839.27 (true) to 147667.43 (if believed), `processing_fees` from 4231.94 (true) to 4226.95 (if believed)

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

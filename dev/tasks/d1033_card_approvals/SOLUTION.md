# Solution note: d1033_card_approvals

Family: card_approvals (finance). Draw: natural.

## Answer

- `orders_awaiting_capture`: 259
- `amount_capturable`: 28757.79
- `orders_lost`: 3
- `amount_lost`: 376.36

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 259 (true) to 262 (if believed), `amount_capturable` from 28757.79 (true) to 29134.15 (if believed), `orders_lost` from 3 (true) to 0 (if believed), `amount_lost` from 376.36 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 3): #SC11107, #SC16119, #SC20045

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

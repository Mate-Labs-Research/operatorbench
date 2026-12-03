# Solution note: d1022_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 73
- `amount_capturable`: 2391.78
- `orders_lost`: 1
- `amount_lost`: 41.33

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 73 (true) to 71 (if believed), `amount_capturable` from 2391.78 (true) to 2272.22 (if believed), `orders_lost` from 1 (true) to 0 (if believed), `amount_lost` from 41.33 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 1): #22618

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

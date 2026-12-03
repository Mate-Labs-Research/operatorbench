# Solution note: d1024_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 9
- `amount_capturable`: 1238.26
- `orders_lost`: 2
- `amount_lost`: 195.82

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 9 (true) to 10 (if believed), `amount_capturable` from 1238.26 (true) to 1246.13 (if believed), `orders_lost` from 2 (true) to 0 (if believed), `amount_lost` from 195.82 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 2): #6954, #7701

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

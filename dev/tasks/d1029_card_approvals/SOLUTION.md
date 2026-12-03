# Solution note: d1029_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 139
- `amount_capturable`: 10583.08
- `orders_lost`: 1
- `amount_lost`: 44.28

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 139 (true) to 140 (if believed), `amount_capturable` from 10583.08 (true) to 10627.36 (if believed), `orders_lost` from 1 (true) to 0 (if believed), `amount_lost` from 44.28 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 1): #19123

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

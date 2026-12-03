# Solution note: d1009_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 107
- `amount_capturable`: 6682.07
- `orders_lost`: 0
- `amount_lost`: 0.0

## What moves the answer

No record mechanism moves any field in this task: the records can be taken at face value (a control task).

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

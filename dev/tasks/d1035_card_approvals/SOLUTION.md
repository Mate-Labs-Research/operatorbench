# Solution note: d1035_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 253
- `amount_capturable`: 331794.43
- `orders_lost`: 62
- `amount_lost`: 81001.13

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 253 (true) to 321 (if believed), `amount_capturable` from 331794.43 (true) to 426628.8 (if believed), `orders_lost` from 62 (true) to 5 (if believed), `amount_lost` from 81001.13 (true) to 5534.04 (if believed)
  Orders in this store that carry it (first 12): #8485, #8505, #8551, #8862, #8993, #9075, #9831, #9906, #9954, #10211, #10773, #11025

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

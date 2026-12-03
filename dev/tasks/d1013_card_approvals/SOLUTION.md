# Solution note: d1013_card_approvals

Family: card_approvals (finance). Draw: natural.

## Answer

- `orders_awaiting_capture`: 63
- `amount_capturable`: 12242.58
- `orders_lost`: 9
- `amount_lost`: 1044.28

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 63 (true) to 74 (if believed), `amount_capturable` from 12242.58 (true) to 13615.38 (if believed), `orders_lost` from 9 (true) to 1 (if believed), `amount_lost` from 1044.28 (true) to 107.61 (if believed)
  Orders in this store that carry it (first 11): #4114, #4727, #5534, #6336, #6766, #6893, #7361, #7970, #8693, #9085, #9142

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

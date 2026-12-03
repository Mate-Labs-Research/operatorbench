# Solution note: d1041_card_approvals

Family: card_approvals (finance). Draw: adversarial.

## Answer

- `orders_awaiting_capture`: 2
- `amount_capturable`: 108.9
- `orders_lost`: 9
- `amount_lost`: 648.4

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 2 (true) to 11 (if believed), `amount_capturable` from 108.9 (true) to 776.94 (if believed), `orders_lost` from 9 (true) to 1 (if believed), `amount_lost` from 648.4 (true) to 56.84 (if believed)
  Orders in this store that carry it (first 12): STU4916, STU5717, STU12829, STU15247, STU18660, STU19601, STU22082, STU25894, STU26973, STU28108, STU28241, STU28710

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

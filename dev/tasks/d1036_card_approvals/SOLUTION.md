# Solution note: d1036_card_approvals

Family: card_approvals (finance). Draw: natural.

## Answer

- `orders_awaiting_capture`: 847
- `amount_capturable`: 113372.01
- `orders_lost`: 3
- `amount_lost`: 120.1

## What moves the answer

- **approval_status** moves `orders_awaiting_capture` from 847 (true) to 801 (if believed), `amount_capturable` from 113372.01 (true) to 106542.62 (if believed), `orders_lost` from 3 (true) to 0 (if believed), `amount_lost` from 120.1 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 5): CC4396, CC6984, CC11869, CC17438, CC21461

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

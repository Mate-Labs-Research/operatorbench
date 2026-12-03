# Solution note: d1040_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 1068
- `collected`: 95073.32
- `refunded_to_payment`: 1753.85
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.84
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 1068 (true) to 1066 (if believed), `collected` from 95073.32 (true) to 94705.94 (if believed), `refund_rate_pct` from 1.84 (true) to 1.85 (if believed)
- **test_flag** moves `paid_orders` from 1068 (true) to 1071 (if believed), `collected` from 95073.32 (true) to 95148.27 (if believed)
  Orders in this store that carry it (first 12): 9299, 9444, 9589, 10009, 10062, 10086, 10178, 10317, 10416, 10777, 10799, 10944
- **paid_status** moves `paid_orders` from 1068 (true) to 1069 (if believed)
  Orders in this store that carry it (first 12): 9157, 9589, 9841, 10148, 10317, 10777, 10944, 11210, 11348, 11434, 11518, 11692

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

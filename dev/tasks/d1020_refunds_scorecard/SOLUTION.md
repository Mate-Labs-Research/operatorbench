# Solution note: d1020_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8197
- `collected`: 1040959.66
- `refunded_to_payment`: 7031.16
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.68
- `store_credit_share_pct`: 0.0

## What moves the answer

- **failed_refund** moves `refunded_to_payment` from 7031.16 (true) to 7147.64 (if believed), `refund_rate_pct` from 0.68 (true) to 0.69 (if believed)
  Orders in this store that carry it (first 5): #9418, #14218, #14763, #16793, #17146
- **store_time** moves `paid_orders` from 8197 (true) to 8208 (if believed), `collected` from 1040959.66 (true) to 1042696.01 (if believed), `refund_rate_pct` from 0.68 (true) to 0.67 (if believed)
- **cancel_refund** moves `paid_orders` from 8197 (true) to 8208 (if believed), `collected` from 1040959.66 (true) to 1042627.91 (if believed), `refunded_to_payment` from 7031.16 (true) to 8699.41 (if believed), `refund_rate_pct` from 0.68 (true) to 0.83 (if believed)
  Orders in this store that carry it (first 12): #5987, #6685, #6996, #7181, #7352, #7608, #8894, #9316, #9491, #9968, #11798, #12678
- **paid_status** moves `paid_orders` from 8197 (true) to 8357 (if believed)
  Orders in this store that carry it (first 12): #4908, #4938, #5013, #5014, #5020, #5200, #5340, #5361, #5465, #5490, #5551, #5699

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

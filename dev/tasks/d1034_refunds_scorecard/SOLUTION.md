# Solution note: d1034_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2476
- `collected`: 402628.94
- `refunded_to_payment`: 3434.55
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 0.85
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 2476 (true) to 2462 (if believed), `collected` from 402628.94 (true) to 399551.38 (if believed), `refund_rate_pct` from 0.85 (true) to 0.86 (if believed)
- **test_flag** moves `paid_orders` from 2476 (true) to 2477 (if believed), `collected` from 402628.94 (true) to 402637.51 (if believed)
  Orders in this store that carry it (first 12): #7921, #7924, #8191, #8363, #10533, #11895, #11971, #15178, #15601, #16336, #18044, #18239

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

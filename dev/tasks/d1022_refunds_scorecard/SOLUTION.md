# Solution note: d1022_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8508
- `collected`: 381731.55
- `refunded_to_payment`: 5334.44
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.4
- `store_credit_share_pct`: 0.0

## What moves the answer

- **typed_payment** moves `paid_orders` from 8508 (true) to 8510 (if believed), `collected` from 381731.55 (true) to 381774.6 (if believed)
  Orders in this store that carry it (first 11): #5856, #6810, #7640, #7885, #10523, #11192, #11930, #15584, #16315, #16413, #21921
- **store_time** moves `paid_orders` from 8508 (true) to 8516 (if believed), `collected` from 381731.55 (true) to 381999.73 (if believed), `refunded_to_payment` from 5334.44 (true) to 5360.08 (if believed)
- **test_flag** moves `paid_orders` from 8508 (true) to 8514 (if believed), `collected` from 381731.55 (true) to 382012.46 (if believed)
  Orders in this store that carry it (first 12): #1505, #1676, #2131, #3534, #4255, #4787, #5335, #5856, #6304, #6688, #6810, #7605
- **no_feed** moves `paid_orders` from 8508 (true) to 8499 (if believed), `collected` from 381731.55 (true) to 381370.31 (if believed), `refunded_to_payment` from 5334.44 (true) to 5020.36 (if believed), `refund_rate_pct` from 1.4 (true) to 1.32 (if believed)
  Orders in this store that carry it (first 12): #1219, #1224, #1225, #1236, #1244, #1247, #1271, #1276, #1279, #1297, #1299, #1304
- **paid_status** moves `paid_orders` from 8508 (true) to 8776 (if believed)
  Orders in this store that carry it (first 12): #1267, #1314, #1345, #1400, #1455, #1465, #1472, #1494, #1566, #1761, #1801, #1810

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

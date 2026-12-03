# Solution note: d1006_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8587
- `collected`: 803307.12
- `refunded_to_payment`: 19434.93
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 2.42
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 8587 (true) to 8576 (if believed), `collected` from 803307.12 (true) to 802065.66 (if believed), `refunded_to_payment` from 19434.93 (true) to 19428.46 (if believed)
- **cancel_refund** moves `paid_orders` from 8587 (true) to 8601 (if believed), `collected` from 803307.12 (true) to 804535.13 (if believed), `refunded_to_payment` from 19434.93 (true) to 20662.94 (if believed), `refund_rate_pct` from 2.42 (true) to 2.57 (if believed)
  Orders in this store that carry it (first 12): #7853, #8106, #8544, #8941, #8958, #10071, #10732, #11113, #11236, #11279, #11423, #11457
- **shop_cash** moves `refunded_to_payment` from 19434.93 (true) to 19403.43 (if believed), `store_credit_issued` from 0.0 (true) to 31.5 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.16 (if believed)
  Orders in this store that carry it (first 1): #18068
- **no_feed** moves `paid_orders` from 8587 (true) to 8499 (if believed), `collected` from 803307.12 (true) to 799076.89 (if believed), `refunded_to_payment` from 19434.93 (true) to 16322.68 (if believed), `refund_rate_pct` from 2.42 (true) to 2.04 (if believed)
  Orders in this store that carry it (first 12): #6489, #6490, #6491, #6492, #6493, #6494, #6496, #6497, #6498, #6502, #6503, #6510
- **paid_status** moves `paid_orders` from 8587 (true) to 8814 (if believed)
  Orders in this store that carry it (first 12): #6506, #6737, #6790, #6838, #6883, #6956, #6985, #7189, #7214, #7248, #7270, #7340

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

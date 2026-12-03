# Solution note: d1003_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2883
- `collected`: 313087.49
- `refunded_to_payment`: 92151.13
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 29.43
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 2883 (true) to 2896 (if believed), `collected` from 313087.49 (true) to 315208.37 (if believed), `refunded_to_payment` from 92151.13 (true) to 92335.0 (if believed), `refund_rate_pct` from 29.43 (true) to 29.29 (if believed)
- **shop_cash** moves `refunded_to_payment` from 92151.13 (true) to 92141.13 (if believed), `store_credit_issued` from 0.0 (true) to 10.0 (if believed), `store_credit_share_pct` from 0.0 (true) to 0.01 (if believed)
  Orders in this store that carry it (first 12): #NW9589, #NW9691, #NW10294, #NW10735, #NW12044, #NW12774, #NW12800, #NW12997, #NW13414, #NW13585, #NW14004, #NW14254
- **no_feed** moves `paid_orders` from 2883 (true) to 2878 (if believed), `collected` from 313087.49 (true) to 312802.26 (if believed), `refunded_to_payment` from 92151.13 (true) to 91865.9 (if believed), `refund_rate_pct` from 29.43 (true) to 29.37 (if believed)
  Orders in this store that carry it (first 12): #NW8885, #NW9050, #NW9106, #NW9185, #NW9327, #NW9712, #NW9818, #NW9946, #NW10030, #NW10107, #NW10794, #NW10859
- **paid_status** moves `paid_orders` from 2883 (true) to 3190 (if believed)
  Orders in this store that carry it (first 12): #NW8996, #NW9004, #NW9024, #NW9087, #NW9100, #NW9123, #NW9247, #NW9322, #NW9336, #NW9355, #NW9421, #NW9422

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

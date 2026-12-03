# Solution note: d1033_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 7877
- `collected`: 948941.85
- `refunded_to_payment`: 25437.75
- `store_credit_issued`: 1867.4
- `refund_rate_pct`: 2.88
- `store_credit_share_pct`: 6.84

## What moves the answer

- **store_time** moves `paid_orders` from 7877 (true) to 7872 (if believed), `collected` from 948941.85 (true) to 948533.47 (if believed), `refunded_to_payment` from 25437.75 (true) to 25421.14 (if believed)
- **test_flag** moves `paid_orders` from 7877 (true) to 7878 (if believed), `collected` from 948941.85 (true) to 949099.04 (if believed)
  Orders in this store that carry it (first 12): #SC5554, #SC5610, #SC5648, #SC6109, #SC7232, #SC8247, #SC8379, #SC9284, #SC9601, #SC10599, #SC10605, #SC11303
- **shop_cash** moves `refunded_to_payment` from 25437.75 (true) to 25406.3 (if believed), `store_credit_issued` from 1867.4 (true) to 1898.85 (if believed), `store_credit_share_pct` from 6.84 (true) to 6.95 (if believed)
  Orders in this store that carry it (first 4): #SC13424, #SC14281, #SC21243, #SC25267
- **no_feed** moves `paid_orders` from 7877 (true) to 7875 (if believed), `collected` from 948941.85 (true) to 948659.01 (if believed), `refunded_to_payment` from 25437.75 (true) to 25174.86 (if believed), `refund_rate_pct` from 2.88 (true) to 2.85 (if believed), `store_credit_share_pct` from 6.84 (true) to 6.91 (if believed)
  Orders in this store that carry it (first 12): #SC4971, #SC5192, #SC5226, #SC5279, #SC5320, #SC5521, #SC5628, #SC5644, #SC5664, #SC5742, #SC5799, #SC5846
- **paid_status** moves `paid_orders` from 7877 (true) to 7969 (if believed)
  Orders in this store that carry it (first 12): #SC5259, #SC5633, #SC5899, #SC6227, #SC6358, #SC6364, #SC6366, #SC6437, #SC6446, #SC6538, #SC6836, #SC6878

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

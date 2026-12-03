# Solution note: d1031_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 2899
- `collected`: 933530.21
- `refunded_to_payment`: 142546.38
- `store_credit_issued`: 9.0
- `refund_rate_pct`: 15.27
- `store_credit_share_pct`: 0.01

Also accepted, as a whole (second defensible reading 'lenient'): `refunded_to_payment` = 142555.38, `store_credit_issued` = 0.0, `store_credit_share_pct` = 0.0

## What moves the answer

- **typed_payment** moves `paid_orders` from 2899 (true) to 2900 (if believed), `collected` from 933530.21 (true) to 934116.11 (if believed), `refund_rate_pct` from 15.27 (true) to 15.26 (if believed)
  Orders in this store that carry it (first 2): #13331, #22613
- **store_time** moves `paid_orders` from 2899 (true) to 2889 (if believed), `collected` from 933530.21 (true) to 936117.64 (if believed), `refunded_to_payment` from 142546.38 (true) to 143908.53 (if believed), `refund_rate_pct` from 15.27 (true) to 15.37 (if believed)
- **cancel_refund** moves `paid_orders` from 2899 (true) to 2903 (if believed), `collected` from 933530.21 (true) to 935617.22 (if believed), `refunded_to_payment` from 142546.38 (true) to 144633.39 (if believed), `refund_rate_pct` from 15.27 (true) to 15.46 (if believed)
  Orders in this store that carry it (first 12): #8993, #10011, #10546, #11502, #12888, #13112, #13677, #14908, #15572, #16193, #16738, #19243
- **shop_cash** moves `refunded_to_payment` from 142546.38 (true) to 142516.96 (if believed), `store_credit_issued` from 9.0 (true) to 38.42 (if believed), `store_credit_share_pct` from 0.01 (true) to 0.03 (if believed)
  Orders in this store that carry it (first 8): #8706, #12251, #12496, #18486, #21903, #22404, #23816, #25408
- **no_feed** moves `paid_orders` from 2899 (true) to 2835 (if believed), `collected` from 933530.21 (true) to 914654.13 (if believed), `refunded_to_payment` from 142546.38 (true) to 123833.68 (if believed), `store_credit_issued` from 9.0 (true) to 0.0 (if believed), `refund_rate_pct` from 15.27 (true) to 13.54 (if believed), `store_credit_share_pct` from 0.01 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 12): #8596, #8611, #8623, #8625, #8627, #8634, #8637, #8643, #8644, #8682, #8699, #8702
- **paid_status** moves `paid_orders` from 2899 (true) to 3039 (if believed)
  Orders in this store that carry it (first 12): #8611, #8645, #8657, #8662, #8741, #8746, #8894, #8914, #8937, #8947, #8954, #8955

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

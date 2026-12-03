# Solution note: d1038_refunds_scorecard

Family: refunds_scorecard (finance). Draw: natural.

## Answer

- `paid_orders`: 8176
- `collected`: 493070.48
- `refunded_to_payment`: 36339.1
- `store_credit_issued`: 2781.96
- `refund_rate_pct`: 7.93
- `store_credit_share_pct`: 7.11

Also accepted, as a whole (second defensible reading 'lenient'): `refunded_to_payment` = 36419.48, `store_credit_issued` = 2701.58, `store_credit_share_pct` = 6.91

## What moves the answer

- **store_time** moves `paid_orders` from 8176 (true) to 8167 (if believed), `collected` from 493070.48 (true) to 492603.88 (if believed), `refunded_to_payment` from 36339.1 (true) to 36184.64 (if believed), `refund_rate_pct` from 7.93 (true) to 7.91 (if believed), `store_credit_share_pct` from 7.11 (true) to 7.14 (if believed)
- **cancel_refund** moves `paid_orders` from 8176 (true) to 8190 (if believed), `collected` from 493070.48 (true) to 493781.56 (if believed), `refunded_to_payment` from 36339.1 (true) to 37016.4 (if believed), `refund_rate_pct` from 7.93 (true) to 8.06 (if believed), `store_credit_share_pct` from 7.11 (true) to 6.99 (if believed)
  Orders in this store that carry it (first 12): #9354-US, #9974-US, #10253-US, #10429-US, #12481-US, #12752-US, #12875-US, #13793-US, #14421-US, #14844-US, #15002-US, #15236-US
- **no_feed** moves `paid_orders` from 8176 (true) to 7920 (if believed), `collected` from 493070.48 (true) to 480877.89 (if believed), `refunded_to_payment` from 36339.1 (true) to 26698.04 (if believed), `store_credit_issued` from 2781.96 (true) to 1836.93 (if believed), `refund_rate_pct` from 7.93 (true) to 5.93 (if believed), `store_credit_share_pct` from 7.11 (true) to 6.44 (if believed)
  Orders in this store that carry it (first 12): #8990-US, #8992-US, #8996-US, #9005-US, #9007-US, #9008-US, #9012-US, #9017-US, #9019-US, #9020-US, #9021-US, #9031-US
- **paid_status** moves `paid_orders` from 8176 (true) to 9916 (if believed)
  Orders in this store that carry it (first 12): #8993-US, #8995-US, #8997-US, #8998-US, #9000-US, #9007-US, #9024-US, #9027-US, #9031-US, #9036-US, #9047-US, #9057-US

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

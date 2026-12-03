# Solution note: d1018_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2986
- `collected`: 1174878.45
- `refunded_to_payment`: 84749.04
- `store_credit_issued`: 9270.79
- `refund_rate_pct`: 8.0
- `store_credit_share_pct`: 9.86

## What moves the answer

- **store_time** moves `paid_orders` from 2986 (true) to 2985 (if believed), `collected` from 1174878.45 (true) to 1175296.98 (if believed), `refunded_to_payment` from 84749.04 (true) to 84401.68 (if believed), `refund_rate_pct` from 8.0 (true) to 7.97 (if believed), `store_credit_share_pct` from 9.86 (true) to 9.9 (if believed)
- **cancel_refund** moves `paid_orders` from 2986 (true) to 2989 (if believed), `collected` from 1174878.45 (true) to 1176455.52 (if believed), `refunded_to_payment` from 84749.04 (true) to 86282.21 (if believed), `refund_rate_pct` from 8.0 (true) to 8.12 (if believed), `store_credit_share_pct` from 9.86 (true) to 9.7 (if believed)
  Orders in this store that carry it (first 8): #5079, #5957, #6786, #7407, #8932, #9711, #11936, #12141
- **no_feed** moves `paid_orders` from 2986 (true) to 2888 (if believed), `collected` from 1174878.45 (true) to 1139624.42 (if believed), `refunded_to_payment` from 84749.04 (true) to 51723.69 (if believed), `store_credit_issued` from 9270.79 (true) to 8350.26 (if believed), `refund_rate_pct` from 8.0 (true) to 5.27 (if believed), `store_credit_share_pct` from 9.86 (true) to 13.9 (if believed)
  Orders in this store that carry it (first 12): #4113, #4114, #4115, #4118, #4120, #4122, #4128, #4129, #4131, #4132, #4137, #4139
- **paid_status** moves `paid_orders` from 2986 (true) to 3085 (if believed)
  Orders in this store that carry it (first 12): #4121, #4131, #4215, #4298, #4410, #4469, #4564, #4568, #4639, #4668, #4765, #4782

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

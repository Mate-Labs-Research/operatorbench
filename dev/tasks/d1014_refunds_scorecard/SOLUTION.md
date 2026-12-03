# Solution note: d1014_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 2819
- `collected`: 463745.78
- `refunded_to_payment`: 17849.86
- `store_credit_issued`: 97.08
- `refund_rate_pct`: 3.87
- `store_credit_share_pct`: 0.54

Also accepted, as a whole (second defensible reading 'lenient'): `refunded_to_payment` = 17946.94, `store_credit_issued` = 0.0, `store_credit_share_pct` = 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 2819 (true) to 2801 (if believed), `collected` from 463745.78 (true) to 458403.66 (if believed), `refunded_to_payment` from 17849.86 (true) to 17864.69 (if believed), `refund_rate_pct` from 3.87 (true) to 3.92 (if believed)
- **cancel_refund** moves `paid_orders` from 2819 (true) to 2822 (if believed), `collected` from 463745.78 (true) to 464219.28 (if believed), `refunded_to_payment` from 17849.86 (true) to 18323.36 (if believed), `refund_rate_pct` from 3.87 (true) to 3.97 (if believed), `store_credit_share_pct` from 0.54 (true) to 0.53 (if believed)
  Orders in this store that carry it (first 12): #1542, #2062, #4403, #4613, #4721, #4933, #6741, #7638, #7887, #8278, #9943, #10017
- **no_feed** moves `paid_orders` from 2819 (true) to 2760 (if believed), `collected` from 463745.78 (true) to 456024.24 (if believed), `refunded_to_payment` from 17849.86 (true) to 10652.12 (if believed), `store_credit_issued` from 97.08 (true) to 0.0 (if believed), `refund_rate_pct` from 3.87 (true) to 2.34 (if believed), `store_credit_share_pct` from 0.54 (true) to 0.0 (if believed)
  Orders in this store that carry it (first 12): #1179, #1180, #1181, #1182, #1185, #1186, #1187, #1188, #1189, #1190, #1191, #1192
- **paid_status** moves `paid_orders` from 2819 (true) to 3182 (if believed)
  Orders in this store that carry it (first 12): #1211, #1228, #1270, #1279, #1299, #1302, #1317, #1319, #1331, #1337, #1403, #1405

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

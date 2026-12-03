# Solution note: d1007_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 3498
- `collected`: 276188.3
- `refunded_to_payment`: 24318.59
- `store_credit_issued`: 60.34
- `refund_rate_pct`: 8.83
- `store_credit_share_pct`: 0.25

Also accepted, as a whole (second defensible reading 'lenient'): `refunded_to_payment` = 24378.93, `store_credit_issued` = 0.0, `store_credit_share_pct` = 0.0

## What moves the answer

- **failed_refund** moves `refunded_to_payment` from 24318.59 (true) to 24372.27 (if believed), `refund_rate_pct` from 8.83 (true) to 8.85 (if believed)
  Orders in this store that carry it (first 4): #13173, #15936, #17113, #19918
- **store_time** moves `paid_orders` from 3498 (true) to 3486 (if believed), `collected` from 276188.3 (true) to 275234.56 (if believed), `refunded_to_payment` from 24318.59 (true) to 24298.43 (if believed), `refund_rate_pct` from 8.83 (true) to 8.85 (if believed)
- **cancel_refund** moves `paid_orders` from 3498 (true) to 3499 (if believed), `collected` from 276188.3 (true) to 276231.99 (if believed), `refunded_to_payment` from 24318.59 (true) to 24362.28 (if believed), `refund_rate_pct` from 8.83 (true) to 8.84 (if believed)
  Orders in this store that carry it (first 7): #2510, #10357, #12127, #13144, #16841, #19349, #22140
- **paid_status** moves `paid_orders` from 3498 (true) to 3655 (if believed)
  Orders in this store that carry it (first 12): #1867, #1880, #1981, #2103, #2135, #2267, #2281, #2319, #2364, #2407, #2431, #2438

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1012_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 3428
- `collected`: 691399.56
- `refunded_to_payment`: 9892.77
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.43
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 3428 (true) to 3443 (if believed), `collected` from 691399.56 (true) to 691394.19 (if believed), `refunded_to_payment` from 9892.77 (true) to 9476.99 (if believed), `refund_rate_pct` from 1.43 (true) to 1.37 (if believed)
- **cancel_refund** moves `paid_orders` from 3428 (true) to 3429 (if believed), `collected` from 691399.56 (true) to 691521.04 (if believed), `refunded_to_payment` from 9892.77 (true) to 10014.25 (if believed), `refund_rate_pct` from 1.43 (true) to 1.45 (if believed)
  Orders in this store that carry it (first 12): #4289, #5638, #7382, #8056, #8668, #11862, #14273, #14307, #18138, #18878, #18893, #18905
- **no_feed** moves `paid_orders` from 3428 (true) to 3407 (if believed), `collected` from 691399.56 (true) to 687244.59 (if believed), `refunded_to_payment` from 9892.77 (true) to 5892.73 (if believed), `refund_rate_pct` from 1.43 (true) to 0.86 (if believed)
  Orders in this store that carry it (first 12): #2628, #2630, #2637, #2639, #2643, #2644, #2649, #2650, #2653, #2654, #2656, #2657
- **paid_status** moves `paid_orders` from 3428 (true) to 3499 (if believed)
  Orders in this store that carry it (first 12): #2660, #2693, #2703, #2712, #2732, #2799, #2815, #2836, #2877, #2898, #2942, #2948

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

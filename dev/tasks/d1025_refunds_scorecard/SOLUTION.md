# Solution note: d1025_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8858
- `collected`: 611664.51
- `refunded_to_payment`: 6461.67
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.06
- `store_credit_share_pct`: 0.0

## What moves the answer

- **store_time** moves `paid_orders` from 8858 (true) to 8849 (if believed), `collected` from 611664.51 (true) to 610351.63 (if believed)
- **cancel_refund** moves `paid_orders` from 8858 (true) to 8873 (if believed), `collected` from 611664.51 (true) to 612994.27 (if believed), `refunded_to_payment` from 6461.67 (true) to 7775.25 (if believed), `refund_rate_pct` from 1.06 (true) to 1.27 (if believed)
  Orders in this store that carry it (first 12): #8339, #8809, #8896, #9137, #9589, #10011, #10229, #10378, #11213, #11374, #11602, #12088
- **no_feed** moves `paid_orders` from 8858 (true) to 8799 (if believed), `collected` from 611664.51 (true) to 608247.32 (if believed), `refunded_to_payment` from 6461.67 (true) to 3906.73 (if believed), `refund_rate_pct` from 1.06 (true) to 0.64 (if believed)
  Orders in this store that carry it (first 12): #8068, #8070, #8073, #8075, #8076, #8079, #8080, #8083, #8084, #8086, #8088, #8089
- **paid_status** moves `paid_orders` from 8858 (true) to 8897 (if believed)
  Orders in this store that carry it (first 12): #9126, #9683, #9875, #9877, #9941, #10239, #11260, #11386, #11391, #11693, #12196, #12872

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

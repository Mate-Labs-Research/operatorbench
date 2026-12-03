# Solution note: d1001_refunds_scorecard

Family: refunds_scorecard (finance). Draw: adversarial.

## Answer

- `paid_orders`: 8159
- `collected`: 1337684.34
- `refunded_to_payment`: 20921.62
- `store_credit_issued`: 0.0
- `refund_rate_pct`: 1.56
- `store_credit_share_pct`: 0.0

## What moves the answer

- **failed_refund** moves `refunded_to_payment` from 20921.62 (true) to 21090.82 (if believed), `refund_rate_pct` from 1.56 (true) to 1.58 (if believed)
  Orders in this store that carry it (first 4): #7734, #16462, #19380, #21684
- **store_time** moves `collected` from 1337684.34 (true) to 1338561.47 (if believed)
- **cancel_refund** moves `paid_orders` from 8159 (true) to 8169 (if believed), `collected` from 1337684.34 (true) to 1339279.77 (if believed), `refunded_to_payment` from 20921.62 (true) to 22517.05 (if believed), `refund_rate_pct` from 1.56 (true) to 1.68 (if believed)
  Orders in this store that carry it (first 12): #4884, #6024, #6303, #6826, #9857, #11011, #12377, #12384, #14462, #15548, #15899, #15940
- **paid_status** moves `paid_orders` from 8159 (true) to 8182 (if believed)
  Orders in this store that carry it (first 12): #5394, #5898, #6169, #6935, #7000, #7129, #8395, #8697, #8862, #8981, #9263, #9973

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

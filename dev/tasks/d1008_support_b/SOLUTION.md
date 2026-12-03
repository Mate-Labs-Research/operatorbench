# Solution note: d1008_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_paid_back_to_payment`: 219.1
- `t1_store_credit_issued`: 0.0
- `t1_still_owed`: 0.0
- `t2_item_left_warehouse`: yes
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 0.0
- `t3_can_return`: yes
- `t3_refund_to_payment`: 75.0
- `t3_store_credit_option`: 75.0
- `t4_paid_back_last_60_days`: 100.76
- `t4_store_credit_last_60_days`: 0.0
- `t4_still_owed`: 0.0
- `t5_successful_charges`: 1
- `t5_total_charged`: 107.56
- `t5_other_charge_was_for`: none
- `t6_carrier_took_parcel`: yes
- `t6_already_sent_again`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

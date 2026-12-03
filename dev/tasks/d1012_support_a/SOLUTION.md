# Solution note: d1012_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_item_left_warehouse`: yes
- `t1_already_refunded`: 0.0
- `t1_refund_due_now`: 0.0
- `t2_successful_charges`: 2
- `t2_total_charged`: 360.38
- `t2_other_charge_was_for`: 2-Pack Kettlebell II
- `t3_carrier_took_parcel`: yes
- `t3_already_sent_again`: none
- `t4_paid_back_last_60_days`: 0.0
- `t4_store_credit_last_60_days`: 0.0
- `t4_still_owed`: 0.0
- `t5_paid_back_to_payment`: 98.99
- `t5_store_credit_issued`: 0.0
- `t5_still_owed`: 0.0
- `t6_can_return`: no
- `t6_refund_to_payment`: 0.0
- `t6_store_credit_option`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1004_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_carrier_took_parcel`: yes
- `t1_already_sent_again`: none
- `t2_net_spend_12m`: 205.9
- `t2_qualifies_for_vip`: no
- `t3_paid_back_to_payment`: 0.0
- `t3_store_credit_issued`: 16.0
- `t3_still_owed`: 0.0
- `t4_successful_charges`: 2
- `t4_total_charged`: 56.36
- `t4_other_charge_was_for`: Atlas Goal Planner Essential
- `t5_can_return`: yes
- `t5_refund_to_payment`: 10.5
- `t5_store_credit_option`: 18.0
- `t6_item_left_warehouse`: no
- `t6_already_refunded`: 0.0
- `t6_refund_due_now`: 33.84

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

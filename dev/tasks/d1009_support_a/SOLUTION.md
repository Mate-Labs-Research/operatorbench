# Solution note: d1009_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_can_return`: no
- `t1_refund_to_payment`: 0.0
- `t1_store_credit_option`: 0.0
- `t2_net_spend_12m`: 85.68
- `t2_qualifies_for_vip`: no
- `t3_paid_back_to_payment`: 0.0
- `t3_store_credit_issued`: 35.7
- `t3_still_owed`: 0.0
- `t4_successful_charges`: 2
- `t4_total_charged`: 118.92
- `t4_other_charge_was_for`: Classic Knit Swaddle | Reusable
- `t5_item_left_warehouse`: yes
- `t5_already_refunded`: 0.0
- `t5_refund_due_now`: 0.0
- `t6_carrier_took_parcel`: yes
- `t6_already_sent_again`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

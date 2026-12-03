# Solution note: d1034_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_net_spend_12m`: 919.93
- `t1_qualifies_for_vip`: yes
- `t2_can_return`: yes
- `t2_refund_to_payment`: 53.24
- `t2_store_credit_option`: 53.24
- `t3_successful_charges`: 1
- `t3_total_charged`: 222.97
- `t3_other_charge_was_for`: none
- `t4_carrier_took_parcel`: yes
- `t4_already_sent_again`: none
- `t5_item_left_warehouse`: yes
- `t5_already_refunded`: 0.0
- `t5_refund_due_now`: 0.0
- `t6_paid_back_to_payment`: 71.95
- `t6_store_credit_issued`: 0.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

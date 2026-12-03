# Solution note: d1026_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_net_spend_12m`: 579.31
- `t1_qualifies_for_vip`: no
- `t2_paid_back_to_payment`: 0.0
- `t2_store_credit_issued`: 0.0
- `t2_still_owed`: 1073.06
- `t3_item_left_warehouse`: yes
- `t3_already_refunded`: 0.0
- `t3_refund_due_now`: 0.0
- `t4_carrier_took_parcel`: yes
- `t4_already_sent_again`: none
- `t5_can_return`: yes
- `t5_refund_to_payment`: 42.54
- `t5_store_credit_option`: 52.54
- `t6_successful_charges`: 2
- `t6_total_charged`: 119.39
- `t6_other_charge_was_for`: Gift-Ready Eco Limited Edition Everyday Cargo Travel Pants II

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

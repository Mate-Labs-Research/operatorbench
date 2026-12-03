# Solution note: d1031_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_successful_charges`: 2
- `t1_total_charged`: 577.08
- `t1_other_charge_was_for`: Willow Cleaning Kit Plus | Value Pack Unscented
- `t2_item_left_warehouse`: yes
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 0.0
- `t3_net_spend_12m`: 690.37
- `t3_qualifies_for_vip`: yes
- `t4_carrier_took_parcel`: yes
- `t4_already_sent_again`: none
- `t5_paid_back_to_payment`: 347.9
- `t5_store_credit_issued`: 0.0
- `t5_still_owed`: 0.0
- `t6_can_return`: yes
- `t6_refund_to_payment`: 173.21
- `t6_store_credit_option`: 173.21

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

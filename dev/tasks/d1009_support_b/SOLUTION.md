# Solution note: d1009_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_carrier_took_parcel`: yes
- `t1_already_sent_again`: none
- `t2_item_left_warehouse`: yes
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 0.0
- `t3_successful_charges`: 1
- `t3_total_charged`: 11.0
- `t3_other_charge_was_for`: none
- `t4_can_return`: no
- `t4_refund_to_payment`: 0.0
- `t4_store_credit_option`: 0.0
- `t5_net_spend_12m`: 235.54
- `t5_qualifies_for_vip`: yes
- `t6_paid_back_to_payment`: 0.0
- `t6_store_credit_issued`: 93.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

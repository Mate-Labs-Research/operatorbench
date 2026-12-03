# Solution note: d1037_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_item_left_warehouse`: yes
- `t1_already_refunded`: 0.0
- `t1_refund_due_now`: 0.0
- `t2_carrier_took_parcel`: no
- `t2_already_sent_again`: WS-20097
- `t3_can_return`: no
- `t3_refund_to_payment`: 0.0
- `t3_store_credit_option`: 0.0
- `t4_paid_back_to_payment`: 0.0
- `t4_store_credit_issued`: 26.08
- `t4_still_owed`: 0.0
- `t5_net_spend_12m`: 437.8
- `t5_qualifies_for_vip`: no
- `t6_successful_charges`: 1
- `t6_total_charged`: 163.32
- `t6_other_charge_was_for`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

# Solution note: d1033_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_carrier_took_parcel`: no
- `t1_already_sent_again`: #SC15399
- `t2_item_left_warehouse`: no
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 239.45
- `t3_net_spend_12m`: 253.98
- `t3_qualifies_for_vip`: yes
- `t4_paid_back_to_payment`: 0.0
- `t4_store_credit_issued`: 29.4
- `t4_still_owed`: 0.0
- `t5_can_return`: no
- `t5_refund_to_payment`: 0.0
- `t5_store_credit_option`: 0.0
- `t6_successful_charges`: 1
- `t6_total_charged`: 189.56
- `t6_other_charge_was_for`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

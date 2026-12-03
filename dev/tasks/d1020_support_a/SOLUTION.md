# Solution note: d1020_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_can_return`: no
- `t1_refund_to_payment`: 0.0
- `t1_store_credit_option`: 0.0
- `t2_successful_charges`: 1
- `t2_total_charged`: 121.9
- `t2_other_charge_was_for`: none
- `t3_net_spend_12m`: 341.16
- `t3_qualifies_for_vip`: yes
- `t4_item_left_warehouse`: yes
- `t4_already_refunded`: 0.0
- `t4_refund_due_now`: 0.0
- `t5_paid_back_to_payment`: 0.0
- `t5_store_credit_issued`: 0.0
- `t5_still_owed`: 6.11
- `t6_carrier_took_parcel`: no
- `t6_already_sent_again`: #21756

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

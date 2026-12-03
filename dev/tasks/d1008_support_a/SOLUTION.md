# Solution note: d1008_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_successful_charges`: 1
- `t1_total_charged`: 229.85
- `t1_other_charge_was_for`: none
- `t2_carrier_took_parcel`: no
- `t2_already_sent_again`: #21263
- `t3_paid_back_to_payment`: 303.98
- `t3_store_credit_issued`: 0.0
- `t3_still_owed`: 0.0
- `t4_can_return`: yes
- `t4_refund_to_payment`: 92.61
- `t4_store_credit_option`: 92.61
- `t5_net_spend_12m`: 537.06
- `t5_qualifies_for_vip`: no
- `t6_item_left_warehouse`: yes
- `t6_already_refunded`: 0.0
- `t6_refund_due_now`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

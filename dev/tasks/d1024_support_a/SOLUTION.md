# Solution note: d1024_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_item_left_warehouse`: yes
- `t1_already_refunded`: 0.0
- `t1_refund_due_now`: 0.0
- `t2_net_spend_12m`: 100.17
- `t2_qualifies_for_vip`: no
- `t3_carrier_took_parcel`: yes
- `t3_already_sent_again`: #11066
- `t4_paid_back_to_payment`: 6.74
- `t4_store_credit_issued`: 0.0
- `t4_still_owed`: 0.0
- `t5_can_return`: yes
- `t5_refund_to_payment`: 59.09
- `t5_store_credit_option`: 66.59
- `t6_successful_charges`: 1
- `t6_total_charged`: 48.85
- `t6_other_charge_was_for`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

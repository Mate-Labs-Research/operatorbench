# Solution note: d1028_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_carrier_took_parcel`: yes
- `t1_already_sent_again`: none
- `t2_net_spend_12m`: 233.2
- `t2_qualifies_for_vip`: yes
- `t3_paid_back_to_payment`: 75.6
- `t3_store_credit_issued`: 0.0
- `t3_still_owed`: 0.0
- `t4_can_return`: yes
- `t4_refund_to_payment`: 28.8
- `t4_store_credit_option`: 28.8
- `t5_item_left_warehouse`: yes
- `t5_already_refunded`: 0.0
- `t5_refund_due_now`: 0.0
- `t6_successful_charges`: 2
- `t6_total_charged`: 107.19
- `t6_other_charge_was_for`: Signature Pine Refill Room Spray Original

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

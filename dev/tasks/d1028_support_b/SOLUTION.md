# Solution note: d1028_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_successful_charges`: 2
- `t1_total_charged`: 107.19
- `t1_other_charge_was_for`: Signature Pine Refill Room Spray Original
- `t2_item_left_warehouse`: no
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 25.2
- `t3_paid_back_to_payment`: 75.6
- `t3_store_credit_issued`: 0.0
- `t3_still_owed`: 0.0
- `t4_net_spend_12m`: 229.95
- `t4_qualifies_for_vip`: yes
- `t5_can_return`: yes
- `t5_refund_to_payment`: 27.99
- `t5_store_credit_option`: 27.99
- `t6_carrier_took_parcel`: yes
- `t6_already_sent_again`: none

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

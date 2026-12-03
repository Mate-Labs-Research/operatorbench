# Solution note: d1007_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_item_left_warehouse`: yes
- `t1_already_refunded`: 0.0
- `t1_refund_due_now`: 0.0
- `t2_successful_charges`: 2
- `t2_total_charged`: 38.37
- `t2_other_charge_was_for`: Essential Nova Fox Plush
- `t3_can_return`: yes
- `t3_refund_to_payment`: 34.19
- `t3_store_credit_option`: 34.19
- `t4_paid_back_to_payment`: 0.0
- `t4_store_credit_issued`: 0.0
- `t4_still_owed`: 22.9
- `t5_carrier_took_parcel`: yes
- `t5_already_sent_again`: none
- `t6_net_spend_12m`: 382.31
- `t6_qualifies_for_vip`: no

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

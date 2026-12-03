# Solution note: d1041_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_successful_charges`: 2
- `t1_total_charged`: 165.27
- `t1_other_charge_was_for`: Family Size Alpine Omega-3 Capsule Original
- `t2_can_return`: no
- `t2_refund_to_payment`: 0.0
- `t2_store_credit_option`: 0.0
- `t3_carrier_took_parcel`: no
- `t3_already_sent_again`: STU25293
- `t4_item_left_warehouse`: yes
- `t4_already_refunded`: 0.0
- `t4_refund_due_now`: 0.0
- `t5_net_spend_12m`: 202.28
- `t5_qualifies_for_vip`: yes
- `t6_paid_back_to_payment`: 31.5
- `t6_store_credit_issued`: 0.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

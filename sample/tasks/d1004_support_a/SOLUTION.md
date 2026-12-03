# Solution note: d1004_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_item_left_warehouse`: no
- `t1_already_refunded`: 0.0
- `t1_refund_due_now`: 33.84
- `t2_can_return`: yes
- `t2_refund_to_payment`: 5.3
- `t2_store_credit_option`: 12.8
- `t3_paid_back_to_payment`: 0.0
- `t3_store_credit_issued`: 15.78
- `t3_still_owed`: 0.0
- `t4_carrier_took_parcel`: yes
- `t4_already_sent_again`: none
- `t5_successful_charges`: 2
- `t5_total_charged`: 61.75
- `t5_other_charge_was_for`: Saltwater Bookmark Set Limited
- `t6_paid_back_last_60_days`: 0.0
- `t6_store_credit_last_60_days`: 0.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

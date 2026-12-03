# Solution note: d1003_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_can_return`: yes
- `t1_refund_to_payment`: 41.25
- `t1_store_credit_option`: 41.25
- `t2_item_left_warehouse`: yes
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 0.0
- `t3_successful_charges`: 1
- `t3_total_charged`: 61.48
- `t3_other_charge_was_for`: none
- `t4_paid_back_to_payment`: 303.08
- `t4_store_credit_issued`: 0.0
- `t4_still_owed`: 0.0
- `t5_carrier_took_parcel`: yes
- `t5_already_sent_again`: none
- `t6_paid_back_last_60_days`: 0.0
- `t6_store_credit_last_60_days`: 0.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

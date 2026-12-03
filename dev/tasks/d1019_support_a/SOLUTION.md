# Solution note: d1019_support_a

Family: support_a (support). Draw: natural.

## Answer

- `t1_paid_back_to_payment`: 0.0
- `t1_store_credit_issued`: 32.09
- `t1_still_owed`: 0.0
- `t2_carrier_took_parcel`: yes
- `t2_already_sent_again`: none
- `t3_can_return`: yes
- `t3_refund_to_payment`: 33.7
- `t3_store_credit_option`: 33.7
- `t4_successful_charges`: 1
- `t4_total_charged`: 100.26
- `t4_other_charge_was_for`: none
- `t5_item_left_warehouse`: yes
- `t5_already_refunded`: 0.0
- `t5_refund_due_now`: 0.0
- `t6_paid_back_last_60_days`: 0.0
- `t6_store_credit_last_60_days`: 0.0
- `t6_still_owed`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

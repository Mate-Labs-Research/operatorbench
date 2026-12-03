# Solution note: d1013_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_paid_back_to_payment`: 97.46
- `t1_store_credit_issued`: 0.0
- `t1_still_owed`: 0.0
- `t2_item_left_warehouse`: yes
- `t2_already_refunded`: 0.0
- `t2_refund_due_now`: 0.0
- `t3_paid_back_last_60_days`: 0.0
- `t3_store_credit_last_60_days`: 0.0
- `t3_still_owed`: 0.0
- `t4_carrier_took_parcel`: no
- `t4_already_sent_again`: #6849
- `t5_successful_charges`: 1
- `t5_total_charged`: 107.77
- `t5_other_charge_was_for`: none
- `t6_can_return`: yes
- `t6_refund_to_payment`: 95.6
- `t6_store_credit_option`: 95.6

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

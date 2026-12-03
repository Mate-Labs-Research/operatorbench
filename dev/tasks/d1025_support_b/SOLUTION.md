# Solution note: d1025_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_carrier_took_parcel`: yes
- `t1_already_sent_again`: none
- `t2_paid_back_last_60_days`: 0.0
- `t2_store_credit_last_60_days`: 0.0
- `t2_still_owed`: 0.0
- `t3_successful_charges`: 2
- `t3_total_charged`: 57.69
- `t3_other_charge_was_for`: Party Travel Board Game Essential | Value Pack
- `t4_paid_back_to_payment`: 47.75
- `t4_store_credit_issued`: 0.0
- `t4_still_owed`: 0.0
- `t5_item_left_warehouse`: yes
- `t5_already_refunded`: 0.0
- `t5_refund_due_now`: 0.0
- `t6_can_return`: no
- `t6_refund_to_payment`: 0.0
- `t6_store_credit_option`: 0.0

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

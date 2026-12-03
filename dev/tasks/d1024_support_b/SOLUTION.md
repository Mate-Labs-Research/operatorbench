# Solution note: d1024_support_b

Family: support_b (support). Draw: natural.

## Answer

- `t1_paid_back_last_60_days`: 0.0
- `t1_store_credit_last_60_days`: 0.0
- `t1_still_owed`: 0.0
- `t2_paid_back_to_payment`: 117.11
- `t2_store_credit_issued`: 0.0
- `t2_still_owed`: 0.0
- `t3_item_left_warehouse`: no
- `t3_already_refunded`: 0.0
- `t3_refund_due_now`: 16.19
- `t4_carrier_took_parcel`: yes
- `t4_already_sent_again`: none
- `t5_successful_charges`: 2
- `t5_total_charged`: 106.73
- `t5_other_charge_was_for`: Everyday Seasonal Sampler II | Bestseller Essential Eco Reusable
- `t6_can_return`: yes
- `t6_refund_to_payment`: 8.49
- `t6_store_credit_option`: 15.99

## What moves the answer

A support task: each ticket is answered from what really happened in this store under the policies stated in the question (parcels a carrier really took, refunds whose money or credit really reached the customer, lines that really shipped, charges that really went through, each parcel's delivery day). The trap-blind comparison does not apply to support tasks, so no mechanism list is computed for them.

The answer key is computed by the generator from what really happened in this store (storesim21/families.py and families_ledger.py); the trap-blind answer believes every record.

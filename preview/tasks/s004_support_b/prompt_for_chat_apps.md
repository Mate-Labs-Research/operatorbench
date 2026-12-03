You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 12:00 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment less a $5.00 return fee, or as store credit at full value. Full value is the price the customer paid for the item after discounts, plus its tax.

Ticket 1: Customer C0000391 writes: "I've sent a few things back recently. What have you actually refunded me, and is anything still on its way?"
Ticket 2: "Can I still return one Quick-Dry Towel (Hand) from order #16555? How much would I get back?"
Ticket 3: "I've been charged twice for order #15060! Please refund the duplicate."
Ticket 4: "I sent back items from order #16679 and was told I'd get a refund. Has it gone through?"
Ticket 5: "Hi, my order #16619 never arrived. Can you check what happened?"
Ticket 6: "My order #15405 says everything was delivered, but the Quick-Dry Towel (Sheet) wasn't in the box."

Answer with a JSON object with exactly these fields:
- "t1_paid_back_last_60_days": money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD
- "t1_store_credit_last_60_days": store credit issued to them in the same period, in USD
- "t1_still_owed": refund money we promised them on any order that never reached them, in USD
- "t2_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t2_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t2_store_credit_option": the store credit we would give instead for one unit, or 0, in USD
- "t3_successful_charges": how many charges on this order actually went through to the customer's card or PayPal
- "t3_total_charged": their total, in USD
- "t3_second_charge_paid_for": the product title of an item added to the order after checkout and charged on its own (whenever that charge went through), or "none" if there is no such charge
- "t4_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t4_store_credit_issued": store credit we have actually issued on this order, in USD
- "t4_still_owed": refund money we promised but that never reached the customer, in USD
- "t5_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t5_resent_on": the order number of a free resend we already created for it (for example "#1234"), or "none"
- "t6_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t6_already_refunded": what we have already refunded for that item, in USD
- "t6_refund_due_now": what we should refund now under our policy, in USD

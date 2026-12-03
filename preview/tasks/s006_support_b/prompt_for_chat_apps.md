You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 12:00 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment less a $7.50 return fee, or as store credit at full value. Full value is the price the customer paid for the item after discounts, plus its tax.

Ticket 1: "I sent back items from order #13256 and was told I'd get a refund. Has it gone through?"
Ticket 2: Customer C0000315 writes: "Do I qualify for VIP yet? I feel like I've spent a lot with you this year."
Ticket 3: "Hi, my order #13120 never arrived. Can you check what happened?"
Ticket 4: "My order #12104 says everything was delivered, but the Protein Powder (30 servings) wasn't in the box."
Ticket 5: "I've been charged twice for order #13706! Please refund the duplicate."
Ticket 6: "Can I still return one Vitamin D3 Capsule (120 count) from order #13320? How much would I get back?"

Answer with a JSON object with exactly these fields:
- "t1_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t1_store_credit_issued": store credit we have actually issued on this order, in USD
- "t1_still_owed": refund money we promised but that never reached the customer, in USD
- "t2_net_spend_12m": what this customer paid us on orders placed in the 365 days (8,760 hours) before now, by any payment method (gift cards included), less the money and store credit we have given back to them on those orders, in USD
- "t2_qualifies_for_vip": "yes" if that is $150 or more, otherwise "no"
- "t3_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t3_resent_on": the order number of a free resend we already created for it (for example "#1234"), or "none"
- "t4_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t4_already_refunded": what we have already refunded for that item, in USD
- "t4_refund_due_now": what we should refund now under our policy, in USD
- "t5_successful_charges": how many charges on this order actually went through to the customer's card or PayPal
- "t5_total_charged": their total, in USD
- "t5_second_charge_paid_for": the product title of an item added to the order after checkout and charged on its own (whenever that charge went through), or "none" if there is no such charge
- "t6_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t6_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t6_store_credit_option": the store credit we would give instead for one unit, or 0, in USD

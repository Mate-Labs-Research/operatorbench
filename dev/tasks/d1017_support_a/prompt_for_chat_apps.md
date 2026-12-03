You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 02:01 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment less a $5.00 return fee, or as store credit at full value. Full value is the price the customer paid for the item after discounts, plus its tax.
- Shop Cash that customers spend with us counts as a payment, and Shop Cash put back on a refund counts as money paid back to the original payment method, not as store credit.

Ticket 1: "Hiya, just checking on my order AC-21521, it hasn't come yet. I've ordered from you for a while. Should I file something? Sent from my mobile"
Ticket 2: "Can I still return one Northside Drop Earring II - Heavyweight (Silver) from order AC-22455? How much would I get back?"
Ticket 3: "Hi order number AC-21558 caem but the Hoop Set Earring Lite was missing! I received only one box and the email said 2. thos was not the first time this has happened. Is it still coming? Appreciate it!"
Ticket 4: "Greetings, Two transactions are showing for my last order AC-22976! my bank told me to contact you first. This was not the first time this has happened! Pls sort this out. Lmk what you need from me."
Ticket 5: "Hi, I mailed back the Canyon Tennis Pair Necklace XL - Gift-Ready from order AC-16216 and haven't received a refund It's super frustrating. I need a confirmation. Thx in advance Thanks!"
Ticket 6: Customer C0010511 writes: "I've sent a few things back recently. What have you actually refunded me, and is anything still on its way?"

Answer with a JSON object with exactly these fields:
- "t1_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t1_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "AC-1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t2_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t2_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t2_store_credit_option": the store credit we would give instead for one unit, or 0, in USD
- "t3_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t3_already_refunded": what we have already refunded for that item, in USD
- "t3_refund_due_now": what we should refund now under our policy, in USD
- "t4_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t4_total_charged": their total, in USD
- "t4_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t5_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t5_store_credit_issued": store credit we have actually issued on this order, in USD
- "t5_still_owed": refund money we promised but that never reached the customer, in USD
- "t6_paid_back_last_60_days": money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD
- "t6_store_credit_last_60_days": store credit issued to them in the same period, in USD
- "t6_still_owed": refund money we promised them on any order that never reached them, in USD

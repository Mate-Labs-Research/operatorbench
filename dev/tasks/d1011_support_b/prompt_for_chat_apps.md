You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 06:06 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment, or as store credit, at full value. Full value is the price the customer paid for the item after discounts, plus its tax.
- Shop Cash that customers spend with us counts as a payment, and Shop Cash put back on a refund counts as money paid back to the original payment method, not as store credit.

Ticket 1: Customer C0000049 writes: "I've sent a few things back recently. What have you actually refunded me, and is anything still on its way?"
Ticket 2: "Hi there, Need my recent order 17640 by next week - is it on the way?? The site says it shipped but nothing moves. I'm a bit annoyed! Should I wait? Appreciate it Sent from my mobile"
Ticket 3: "I was charged twice for order #11280! i have a screenshot of my statement. Pls fix this."
Ticket 4: "Can I still return one Travel Size French Press Mini Mini (Standard) from order #17682? How much would I get back?"
Ticket 5: "Hi You said I would get a refund for my order #13983 but nothing yet. The return tracking says it was delivered to you on week. Tbh, pretty fed up Pls issue my refund. Let me know what you need frlm me. Thanks!"
Ticket 6: "my order (#15503) came but the Limited Edition Handmade Tote Plus was missing. The box seemed sealed. I am a bit concerned! Is it still coming??"

Answer with a JSON object with exactly these fields:
- "t1_paid_back_last_60_days": money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD
- "t1_store_credit_last_60_days": store credit issued to them in the same period, in USD
- "t1_still_owed": refund money we promised them on any order that never reached them, in USD
- "t2_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t2_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "#1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t3_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t3_total_charged": their total, in USD
- "t3_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t4_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t4_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t4_store_credit_option": the store credit we would give instead for one unit, or 0, in USD
- "t5_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t5_store_credit_issued": store credit we have actually issued on this order, in USD
- "t5_still_owed": refund money we promised but that never reached the customer, in USD
- "t6_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t6_already_refunded": what we have already refunded for that item, in USD
- "t6_refund_due_now": what we should refund now under our policy, in USD

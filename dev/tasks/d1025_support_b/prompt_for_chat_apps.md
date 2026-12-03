You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 03:54 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment less a $7.50 return fee, or as store credit at full value. Full value is the price the customer paid for the item after discounts, plus its tax.

Ticket 1: "I'm writing regarding an order. Can you tell me the status of my order number #20988, please? I ordered the Party Board Game Mini | Vintage Wash Natural. I am really upset I'd like a tracking number. Appreciate the help"
Ticket 2: Customer C0007489 writes: "I've sent a few things back recently. What have you actually refunded me, and is anything still on its way?"
Ticket 3: "Good afternoon, I see two charges on order 29485 Tbh really fed up Can you check?"
Ticket 4: "Hello team, It has been over a week since you received my reeturn for order 19459 and still no refund! Could you confirm when it was sent?"
Ticket 5: "Hi, Opened my order 22898 but there was no Signature Mystery Puzzle | Classic. I checked all the filler again. i understand it's a busy time, but still... Please reufnd the item"
Ticket 6: "Can I still return one Party Board Game Mini | Vintage Wash Natural (Standard) from order #24242? How much would I get back?"

Answer with a JSON object with exactly these fields:
- "t1_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t1_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "#1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t2_paid_back_last_60_days": money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD
- "t2_store_credit_last_60_days": store credit issued to them in the same period, in USD
- "t2_still_owed": refund money we promised them on any order that never reached them, in USD
- "t3_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t3_total_charged": their total, in USD
- "t3_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t4_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t4_store_credit_issued": store credit we have actually issued on this order, in USD
- "t4_still_owed": refund money we promised but that never reached the customer, in USD
- "t5_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t5_already_refunded": what we have already refunded for that item, in USD
- "t5_refund_due_now": what we should refund now under our policy, in USD
- "t6_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t6_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t6_store_credit_option": the store credit we would give instead for one unit, or 0, in USD

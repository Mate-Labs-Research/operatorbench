You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 20:59 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment, or as store credit, at full value. Full value is the price the customer paid for the item after discounts, plus its tax.

Ticket 1: "Hi, I see 2 charges for my order 23676! Which one is the second charge for?"
Ticket 2: "Morning, The tracking for my order #20532 hasn't updated in 3 weks. i understand it's a busy time, but still... Should I file something?"
Ticket 3: "Hello, I returned my Poplin Top - Handmade Natural Premium from my order no. #24888 and still haven't gotten the refund! i got a confirmation saying the refund was processed. but nothing on my cadr. Please process my refund. Thanks!"
Ticket 4: "Can I still return one Limited Edition Small Batch Essential Waterproof Wide Leg Pants Pro (10) from order #26194? How much would I get back?"
Ticket 5: Customer C0002397 writes: "Do I qualify for VIP yet? I feel like I've spent a lot with you this year."
Ticket 6: "Hola En la orden #25347 no llegó la Limited Edition Small Batch Essential Waterproof Wide Leg Pants Pro. La necesito para un regalo. Quiero un reembolso por ese artículo. Quedo atenta a su respuesta."

Answer with a JSON object with exactly these fields:
- "t1_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t1_total_charged": their total, in USD
- "t1_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t2_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t2_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "#1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t3_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t3_store_credit_issued": store credit we have actually issued on this order, in USD
- "t3_still_owed": refund money we promised but that never reached the customer, in USD
- "t4_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t4_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t4_store_credit_option": the store credit we would give instead for one unit, or 0, in USD
- "t5_net_spend_12m": what this customer paid us on orders placed in the 365 days (8,760 hours) before now, by any payment method (gift cards included), less the money and store credit we have given back to them on those orders, in USD
- "t5_qualifies_for_vip": "yes" if that is $600 or more, otherwise "no"
- "t6_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t6_already_refunded": what we have already refunded for that item, in USD
- "t6_refund_due_now": what we should refund now under our policy, in USD

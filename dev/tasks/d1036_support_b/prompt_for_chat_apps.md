You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 07:38 UTC on November 30, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment, or as store credit, at full value. Full value is the price the customer paid for the item after discounts, plus its tax.
- Shop Cash that customers spend with us counts as a payment, and Shop Cash put back on a refund counts as money paid back to the original payment method, not as store credit.

Ticket 1: "Hey, I was charged twice for the order CC16821! Both are pending on the day I ordered. Please help!! Pls sort this out! Have a good day"
Ticket 2: "hi folks, It has been over a week since tracking shows u got my return for my order from 9/8/26 for $33.64 USD, I haven't been refunded. I need this for my trip. I'd like the refund!"
Ticket 3: Customer C0001364 writes: "I've sent a few things back recently. What have you actually refunded me, and is anything still on its way?"
Ticket 4: "buenas tardes, Les escribo por un problema con un pedido. Hice mi pedido del 10/10/2026 (el Canyon Stock Pot Cookware Mini) hace dos semanas y no lo he recibido. Estoy un poco preocupado. Si se perdió, ¿pueden enviarlo de nuevo?"
Ticket 5: "Can I still return one Saucepan Signature Cookware (10") from order CC20990? How much would I get back?"
Ticket 6: "GOOD MORNING, I ONLY GOT PART OF MY ORDER CC16256 - THE Northside Dutch Oven Cookware WAS MISSING! THE BOX LOOKED OPENED AND RETAPED. PLEASE HELP. I'D LIKE A REFUND FOR IT!"

Answer with a JSON object with exactly these fields:
- "t1_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t1_total_charged": their total, in USD
- "t1_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t2_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t2_store_credit_issued": store credit we have actually issued on this order, in USD
- "t2_still_owed": refund money we promised but that never reached the customer, in USD
- "t3_paid_back_last_60_days": money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD
- "t3_store_credit_last_60_days": store credit issued to them in the same period, in USD
- "t3_still_owed": refund money we promised them on any order that never reached them, in USD
- "t4_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t4_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "CC1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t5_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t5_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t5_store_credit_option": the store credit we would give instead for one unit, or 0, in USD
- "t6_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t6_already_refunded": what we have already refunded for that item, in USD
- "t6_refund_due_now": what we should refund now under our policy, in USD

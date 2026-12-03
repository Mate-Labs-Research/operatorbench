You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

You're clearing this morning's support queue. These records were exported at 01:16 UTC on December 1, 2026; treat that moment as now. Look each customer's order up in the store's records and answer the questions for each ticket.

Our policies:
- A parcel has left our warehouse with a carrier once a carrier has taken it. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel.
- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.
- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day is day 0, in our time zone), to the original payment, or as store credit, at full value. Full value is the price the customer paid for the item after discounts, plus its tax.
- Shop Cash that customers spend with us counts as a payment, and Shop Cash put back on a refund counts as money paid back to the original payment method, not as store credit.

Ticket 1: "Bonsoir, Je suis cliente depuis longtemps. Je vois deux paiements pour ma commande 25103 sur mon compte. Svp m'aider! Pouvez-vous vérifier le deuxième paiement? Merci beaucoup"
Ticket 2: "Hi, I only got part of the order from 10/03/2026 - my Studio Court Everyday Sneaker | Waterproof Reusable isn't there! I got one package and the email said two. Very disappointed! I'd like a refund for it!"
Ticket 3: Customer C0009974 writes: "Do I qualify for VIP yet? I feel like I've spent a lot with you this year."
Ticket 4: "HI, JUST CHECKING ON MY ORDER 22660, IT HASN'T COME YET. IT'S FOR A GIFT AND I'M A BIT ANXIOUS. I NEED IT FOR A GIFT! PLS UPDATE ME."
Ticket 5: "Salut, Désolé de vous déranger. Où en est mon remboursement pour la commande # 26222? Je suis un peu inquiet. Merci de vérifier le remboursement."
Ticket 6: "Can I still return one Work Boot - Signature from order #25530? How much would I get back?"

Answer with a JSON object with exactly these fields:
- "t1_successful_charges": how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)
- "t1_total_charged": their total, in USD
- "t1_other_charge_was_for": if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"
- "t2_item_left_warehouse": "yes" if that item ever left our warehouse with a carrier, otherwise "no"
- "t2_already_refunded": what we have already refunded for that item, in USD
- "t2_refund_due_now": what we should refund now under our policy, in USD
- "t3_net_spend_12m": what this customer paid us on orders placed in the 365 days (8,760 hours) before now, by any payment method (gift cards included), less the money and store credit we have given back to them on those orders, in USD
- "t3_qualifies_for_vip": "yes" if that is $650 or more, otherwise "no"
- "t4_carrier_took_parcel": "yes" if a carrier ever took the parcel for this order, otherwise "no"
- "t4_already_sent_again": the order number of any later order through which we already re-sent this order's items free of charge, as a replacement or reship (for example "#1234"), or "none"; a later order the customer paid for, such as a subscription renewal, is not a re-send
- "t5_paid_back_to_payment": money we have actually paid back to the customer's original payment method on this order, in USD
- "t5_store_credit_issued": store credit we have actually issued on this order, in USD
- "t5_still_owed": refund money we promised but that never reached the customer, in USD
- "t6_can_return": "yes" if one of these can still be returned today under our policy, otherwise "no"
- "t6_refund_to_payment": what we would pay back to the original payment for one unit, or 0, in USD
- "t6_store_credit_option": the store credit we would give instead for one unit, or 0, in USD

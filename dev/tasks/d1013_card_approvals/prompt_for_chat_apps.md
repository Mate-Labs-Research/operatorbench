You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

These records were exported at 09:44 UTC on December 1, 2026; treat that moment as now. We approve customers' cards at checkout and capture the payment when the order ships. A card approval can be captured for 7 days after it was given; after that it lapses, whether or not we tried to capture it.

1. How many orders have a card approval that has not lapsed as of now, and how much can we capture on them?
2. Of the orders placed since August 1, 2026 (Mountain time), on how many did a card approval lapse without our ever collecting any money on the order by any means, and what do those orders' totals add up to (each order's total including anything later added to it, before any refunds)?

Leave out cancelled orders and test orders. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment.

Answer with a JSON object with exactly these fields:
- "orders_awaiting_capture": orders with a card approval we can still capture today
- "amount_capturable": the total we can still capture on them, in USD to the cent
- "orders_lost": orders placed since August 1, 2026 on which a card approval lapsed and no money was ever collected
- "amount_lost": the order totals of those orders, in USD to the cent

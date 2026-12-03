You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

I want to know how fast we shipped in August 2026.

These records were exported at 08:58 UTC on December 2, 2026; treat that moment as now. Measure the orders placed in August 2026 (Mountain time) that we ship to customers and that customers paid for. Leave out cancelled orders, test orders, sales made in person, and orders with nothing left on them to ship. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. Judge each order only by its own parcels, and only by the items still on it today (ordered, less anything refunded or removed). An item has been sent when a carrier has taken the parcel it is in. A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no tracking event counts as taken when its label was made (or when we marked the order sent without tracking), unless its items were sent again on a later order because it never left; a label printed again counts from the new label's first event. A cancelled fulfillment is not a parcel. An order's first parcel counts whatever later happened to the items in it.

1. What share of these orders had their first parcel taken by a carrier within 3 business days? Business days are Monday to Friday, Mountain time; the day the order was placed does not count, an order placed on a weekend is treated as placed on the next Monday, and the parcel must have been taken by the end of the third business day after that.
2. How many of these orders still had at least one item that had not been sent by the end of September 30, 2026 (Mountain time)?

Answer with a JSON object with exactly these fields:
- "orders": the number of orders measured
- "first_parcel_within_3_business_days_pct": the share of those orders, as a percentage to two decimals (12.34 means 12.34%)
- "not_fully_sent_by_cutoff": how many of those orders still had an item not yet sent by the end of September 30, 2026

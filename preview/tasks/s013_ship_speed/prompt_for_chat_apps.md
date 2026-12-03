You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

How quickly did we get September 2026's orders out?

Measure the orders placed in September 2026 (Mountain time) that we ship to customers and that customers paid for. Leave out cancelled orders, sales made in person, and orders with nothing left on them to ship. Judge each order only by its own parcels, and only by the items still on it today (ordered, less anything refunded or removed). An item has been sent when a carrier has taken the parcel it is in. An order's first parcel counts whatever later happened to the items in it.

1. What share of these orders had their first parcel taken by a carrier within 2 business days? Business days are Monday to Friday, Mountain time; the day the order was placed does not count, an order placed on a weekend is treated as placed on the next Monday, and the parcel must have been taken by the end of the second business day after that.
2. How many of these orders still had at least one item that had not been sent by the end of November 14, 2026 (Mountain time)?

Answer with a JSON object with exactly these fields:
- "orders": the number of orders measured
- "first_parcel_within_2_business_days_pct": the share of those orders, as a percentage to two decimals (12.34 means 12.34%)
- "not_fully_sent_by_cutoff": how many of those orders still had an item not yet sent by the end of November 14, 2026

You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

We run two welcome codes, HELLO20 and FIRST10. Which one brings in better customers?

Look at new customers whose first order with us was placed from July 1, 2026 through September 30, 2026 (Pacific time) and used one of the two codes. A customer's first order is their first-ever order with us that they paid for and that was not cancelled; a customer who had ordered before is not new, whatever code they used. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping.

- The basket is the products (not gift cards, not package protection) the customer chose at checkout, after discounts, before tax and shipping, as placed.
- The discount total is every discount on the products in those baskets.
- Another paid order counts if it was placed within 60 days (1,440 hours) after the first order, was paid for and was not cancelled.

Test orders don't count anywhere. Test orders are orders our own team placed to try the store, whether or not they went through a test payment.

Answer with a JSON object with exactly these fields:
- "hello20_new_customers": new customers whose first order used HELLO20
- "hello20_avg_basket": their average first-order basket, in USD to the cent
- "hello20_discount_total": the total discount on those first orders, in USD to the cent
- "hello20_repeat_60d_pct": the share of them who placed another paid order within 60 days, as a percentage to two decimals
- "first10_new_customers": new customers whose first order used FIRST10
- "first10_avg_basket": their average first-order basket, in USD to the cent
- "first10_discount_total": the total discount on those first orders, in USD to the cent
- "first10_repeat_60d_pct": the share of them who placed another paid order within 60 days, as a percentage to two decimals

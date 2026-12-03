You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

We run two welcome codes, FIRST20 and WELCOME20. Which one brings in better customers?

Look at new customers whose first order with us was placed from July 1, 2026 through September 30, 2026 (Central time) and used one of the two codes. A customer's first order is their first-ever order with us that they paid for and that was not cancelled; a customer who had ordered before is not new, whatever code they used.

- The basket is the products (not gift cards, not package protection) the customer chose at checkout, after discounts, before tax and shipping, as placed.
- The discount total is every discount on the products in those baskets.
- Another paid order counts if it was placed within 60 days (1,440 hours) after the first order, was paid for and was not cancelled.

Answer with a JSON object with exactly these fields:
- "first20_new_customers": new customers whose first order used FIRST20
- "first20_avg_basket": their average first-order basket, in USD to the cent
- "first20_discount_total": the total discount on those first orders, in USD to the cent
- "first20_repeat_60d_pct": the share of them who placed another paid order within 60 days, as a percentage to two decimals
- "welcome20_new_customers": new customers whose first order used WELCOME20
- "welcome20_avg_basket": their average first-order basket, in USD to the cent
- "welcome20_discount_total": the total discount on those first orders, in USD to the cent
- "welcome20_repeat_60d_pct": the share of them who placed another paid order within 60 days, as a percentage to two decimals

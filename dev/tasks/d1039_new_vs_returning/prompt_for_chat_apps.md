You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Marketing wants to know how much of November 2026 came from new customers.

Use the orders placed in November 2026 (Eastern time) that customers paid for. Leave out cancelled orders, test orders and orders with no customer record, in November 2026 and in every earlier month. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping. A customer is new in November 2026 if their first-ever order with us that they paid for (and that was not cancelled) was placed in November 2026; otherwise they are returning.

Product sales are what customers paid for products (not gift cards, not package protection) after discounts, before tax and shipping, less the products we have since refunded because they were sent back or never sent (paid back to the original payment method or as store credit). If we refunded a product after sending it, count it as sent back unless the refund's note says it never arrived or the customer kept it. When we kept a return fee, count the returned products at their full value; the fee is not part of this.

Answer with a JSON object with exactly these fields:
- "new_customers": customers whose first paid order was placed in the month
- "returning_customers": customers with a paid order in the month whose first paid order was earlier
- "new_customer_orders": paid orders placed in the month by new customers
- "new_customer_product_sales": product sales on those orders, in USD to the cent
- "returning_customer_product_sales": product sales on returning customers' paid orders in the month, in USD to the cent

You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

How did new and returning customers compare in September 2026?

Use the orders placed in September 2026 (Arizona time) that customers paid for. Leave out cancelled orders and orders with no customer record. A customer is new in September 2026 if their first-ever order with us that they paid for (and that was not cancelled) was placed in September 2026; otherwise they are returning.

Product sales are what customers paid for products (not gift cards, not package protection) after discounts, before tax and shipping, less the products we have since refunded because they were sent back or never sent (paid back to the original payment method or as store credit). When we kept a return fee, count the returned products at their full value; the fee is not part of this.

Answer with a JSON object with exactly these fields:
- "new_customers": customers whose first paid order was placed in the month
- "returning_customers": customers with a paid order in the month whose first paid order was earlier
- "new_customer_orders": paid orders placed in the month by new customers
- "new_customer_product_sales": product sales on those orders, in USD to the cent
- "returning_customer_product_sales": product sales on returning customers' paid orders in the month, in USD to the cent

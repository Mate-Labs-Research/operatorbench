You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

I need our refund scorecard for the orders placed in the third quarter of 2026 (Mountain time), as things stand today.

Use the orders customers paid for, and leave out cancelled orders. Collected is the money customers actually paid us on these orders, with gift cards and store credit counted as payment. Count only money and credit that actually reached the customer.

Answer with a JSON object with exactly these fields:
- "paid_orders": orders placed in the period that customers paid for
- "collected": everything customers paid on those orders, by every payment method, in USD to the cent
- "refunded_to_payment": paid back to customers' original payment methods, in USD to the cent
- "store_credit_issued": given back as store credit, in USD to the cent
- "refund_rate_pct": refunds and store credit together as a share of collected, as a percentage to two decimals
- "store_credit_share_pct": store credit as a share of refunds and store credit together, as a percentage to two decimals

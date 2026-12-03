You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

How much did we give back on the orders placed in September 2026 (Eastern time)? Use the records as they stand today.

Use the orders customers paid for, and leave out cancelled orders and test orders. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Collected is the money customers actually paid us on these orders, with gift cards and store credit counted as payment. Count only money and credit that actually reached the customer. Shop Cash that customers spend with us is paid to us by Shop: count it as payment, and Shop Cash put back on a refund as money paid back to the original payment method. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid and their full totals as collected, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping.

Answer with a JSON object with exactly these fields:
- "paid_orders": orders placed in the period that customers paid for
- "collected": everything customers paid on those orders, by every payment method, in USD to the cent
- "refunded_to_payment": paid back to customers' original payment methods, in USD to the cent
- "store_credit_issued": given back as store credit, in USD to the cent
- "refund_rate_pct": refunds and store credit together as a share of collected, as a percentage to two decimals
- "store_credit_share_pct": store credit as a share of refunds and store credit together, as a percentage to two decimals

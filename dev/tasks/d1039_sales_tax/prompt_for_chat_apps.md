You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our accountant needs the sales tax figures for July 2026. Take the orders placed between July 1, 2026 and July 31, 2026 inclusive (Eastern time). For each state, I need the sales tax customers paid us on them, net of the tax on any items and shipping we have refunded since, whether the refund went to the original payment method or as store credit. When we kept a return fee, it came out of the merchandise amount, so the tax on returned items was still given back in full.

Count every sales tax on an order (state, county, city and district taxes, and any tax on shipping) under the state the order was shipped to; orders shipped outside the US carry none. Count the retail delivery fees some states charge on deliveries as tax. Leave out test orders and orders we were never paid for. Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping.

Answer with a JSON object with exactly these fields:
- "sales_tax_mn": Minnesota, in USD to the cent
- "sales_tax_mi": Michigan, in USD to the cent
- "sales_tax_ne": Nebraska, in USD to the cent
- "sales_tax_other_states": every other state together, in USD to the cent
- "sales_tax_total": all states together, in USD to the cent

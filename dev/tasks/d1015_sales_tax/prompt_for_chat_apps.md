You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Before we remit sales tax for November 2026, I want to check the numbers. For the orders placed from November 1, 2026 through November 30, 2026 (Arizona time), how much sales tax did customers pay us in each state, as things stand today, so after taking off the tax on any items and shipping we have since refunded to customers (to their original payment method or as store credit)? When we kept a return fee, it came out of the merchandise amount, so the tax on returned items was still given back in full.

Count every sales tax on an order (state, county, city and district taxes, and any tax on shipping) under the state the order was shipped to; orders shipped outside the US carry none. Count the retail delivery fees some states charge on deliveries as tax. Leave out test orders and orders we were never paid for. Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them.

Answer with a JSON object with exactly these fields:
- "sales_tax_ca": California, in USD to the cent
- "sales_tax_fl": Florida, in USD to the cent
- "sales_tax_tx": Texas, in USD to the cent
- "sales_tax_pa": Pennsylvania, in USD to the cent
- "sales_tax_ny": New York, in USD to the cent
- "sales_tax_nj": New Jersey, in USD to the cent
- "sales_tax_oh": Ohio, in USD to the cent
- "sales_tax_ga": Georgia, in USD to the cent
- "sales_tax_wa": Washington, in USD to the cent
- "sales_tax_il": Illinois, in USD to the cent
- "sales_tax_other_states": every other state together, in USD to the cent
- "sales_tax_total": all states together, in USD to the cent

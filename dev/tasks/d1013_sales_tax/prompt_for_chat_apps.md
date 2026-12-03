You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our accountant needs the sales tax figures for the third quarter of 2026. Take the orders placed between July 1, 2026 and September 30, 2026 inclusive (Mountain time). For each state, I need the sales tax customers paid us on them, net of the tax on any items and shipping we have refunded since, whether the refund went to the original payment method or as store credit.

Count every sales tax on an order (state, county, city and district taxes, and any tax on shipping) under the state the order was shipped to; orders shipped outside the US carry none. Count the retail delivery fees some states charge on deliveries as tax. Leave out test orders and orders we were never paid for. Test orders are orders our own team placed to try the store, whether or not they went through a test payment.

Answer with a JSON object with exactly these fields:
- "sales_tax_ca": California, in USD to the cent
- "sales_tax_tx": Texas, in USD to the cent
- "sales_tax_fl": Florida, in USD to the cent
- "sales_tax_ny": New York, in USD to the cent
- "sales_tax_pa": Pennsylvania, in USD to the cent
- "sales_tax_il": Illinois, in USD to the cent
- "sales_tax_mi": Michigan, in USD to the cent
- "sales_tax_mn": Minnesota, in USD to the cent
- "sales_tax_oh": Ohio, in USD to the cent
- "sales_tax_wi": Wisconsin, in USD to the cent
- "sales_tax_other_states": every other state together, in USD to the cent
- "sales_tax_total": all states together, in USD to the cent

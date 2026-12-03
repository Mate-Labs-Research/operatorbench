You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Before we remit sales tax for August 2026, I want to check the numbers. Take the orders placed between August 1, 2026 and August 31, 2026 inclusive (Arizona time). For each state, I need the sales tax customers paid us on them, net of the tax on any items and shipping we have refunded since, whether the refund went to the original payment method or as store credit.

Count every sales tax on an order (state, county, city and district taxes, and any tax on shipping) under the state the order was shipped to; orders shipped outside the US carry none. Count the retail delivery fees some states charge on deliveries as tax. Leave out test orders and orders we were never paid for. Test orders are orders our own team placed to try the store, whether or not they went through a test payment. An order counts as paid if the customer paid anything for it, even if only its shipping.

Answer with a JSON object with exactly these fields:
- "sales_tax_ca": California, in USD to the cent
- "sales_tax_fl": Florida, in USD to the cent
- "sales_tax_tx": Texas, in USD to the cent
- "sales_tax_ny": New York, in USD to the cent
- "sales_tax_az": Arizona, in USD to the cent
- "sales_tax_mo": Missouri, in USD to the cent
- "sales_tax_pa": Pennsylvania, in USD to the cent
- "sales_tax_tn": Tennessee, in USD to the cent
- "sales_tax_sc": South Carolina, in USD to the cent
- "sales_tax_wi": Wisconsin, in USD to the cent
- "sales_tax_other_states": every other state together, in USD to the cent
- "sales_tax_total": all states together, in USD to the cent

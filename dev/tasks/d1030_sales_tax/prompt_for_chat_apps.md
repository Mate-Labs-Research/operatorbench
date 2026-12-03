You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Before we remit sales tax for the third quarter of 2026, I want to check the numbers. Take the orders placed between July 1, 2026 and September 30, 2026 inclusive (Atlantic time). For each province, I need the sales tax customers paid us on them, net of the tax on any items and shipping we have refunded since, whether the refund went to the original payment method or as store credit.

Count every sales tax on an order (GST, HST, PST and QST, and any tax on shipping) under the province the order was shipped to; orders shipped outside Canada carry none. Leave out test orders and orders we were never paid for. Test orders are orders our own team placed to try the store, whether or not they went through a test payment. An order counts as paid if the customer paid anything for it, even if only its shipping.

Answer with a JSON object with exactly these fields:
- "sales_tax_on": Ontario, in CAD to the cent
- "sales_tax_qc": Quebec, in CAD to the cent
- "sales_tax_bc": British Columbia, in CAD to the cent
- "sales_tax_ab": Alberta, in CAD to the cent
- "sales_tax_nb": New Brunswick, in CAD to the cent
- "sales_tax_sk": Saskatchewan, in CAD to the cent
- "sales_tax_other_provinces": every other province together, in CAD to the cent
- "sales_tax_total": all provinces together, in CAD to the cent

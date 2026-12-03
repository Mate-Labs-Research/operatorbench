You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our Memorial Day Sale ran from May 20, 2026 through May 26, 2026 (Arizona time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, gift cards and package protection. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_blankets": units of Blankets
- "units_sheets": units of Sheets
- "units_pillows": units of Pillows
- "units_towels": units of Towels
- "units_bath_sets": units of Bath Sets
- "sales_blankets": product sales of Blankets, in USD to the cent
- "sales_sheets": product sales of Sheets, in USD to the cent
- "sales_pillows": product sales of Pillows, in USD to the cent
- "sales_towels": product sales of Towels, in USD to the cent
- "sales_bath_sets": product sales of Bath Sets, in USD to the cent

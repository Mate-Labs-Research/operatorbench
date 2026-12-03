You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our Memorial Day Sale ran from May 20, 2026 through May 26, 2026 (Mountain time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, gift cards and package protection. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_rings": units of Rings
- "units_earrings": units of Earrings
- "units_necklaces": units of Necklaces
- "sales_rings": product sales of Rings, in USD to the cent
- "sales_earrings": product sales of Earrings, in USD to the cent
- "sales_necklaces": product sales of Necklaces, in USD to the cent

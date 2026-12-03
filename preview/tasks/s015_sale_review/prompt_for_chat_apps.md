You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our Memorial Day Sale ran from May 22, 2026 through May 26, 2026 (Central time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, gift cards and package protection. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_outdoor_decor": units of Outdoor Decor
- "units_planters": units of Planters
- "units_tools": units of Tools
- "units_tool_sets": units of Tool Sets
- "sales_outdoor_decor": product sales of Outdoor Decor, in USD to the cent
- "sales_planters": product sales of Planters, in USD to the cent
- "sales_tools": product sales of Tools, in USD to the cent
- "sales_tool_sets": product sales of Tool Sets, in USD to the cent

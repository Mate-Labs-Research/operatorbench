You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our Labor Day Sale ran from September 4, 2026 through September 8, 2026 (Mountain time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, gift cards and package protection. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_powders": units of Powders
- "units_capsules": units of Capsules
- "units_accessories": units of Accessories
- "units_starter_kits": units of Starter Kits
- "sales_powders": product sales of Powders, in USD to the cent
- "sales_capsules": product sales of Capsules, in USD to the cent
- "sales_accessories": product sales of Accessories, in USD to the cent
- "sales_starter_kits": product sales of Starter Kits, in USD to the cent

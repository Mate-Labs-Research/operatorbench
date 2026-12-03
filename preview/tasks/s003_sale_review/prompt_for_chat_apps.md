You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Our Labor Day Sale ran from September 3, 2026 through September 8, 2026 (Eastern time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, gift cards and package protection. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_equipment": units of Equipment
- "units_coffee": units of Coffee
- "units_merch": units of Merch
- "units_tasting_sets": units of Tasting Sets
- "sales_equipment": product sales of Equipment, in USD to the cent
- "sales_coffee": product sales of Coffee, in USD to the cent
- "sales_merch": product sales of Merch, in USD to the cent
- "sales_tasting_sets": product sales of Tasting Sets, in USD to the cent

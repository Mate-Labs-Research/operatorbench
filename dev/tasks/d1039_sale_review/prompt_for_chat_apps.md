You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Merchandising wants the sale numbers. Our Memorial Day Sale ran from May 20, 2026 through May 26, 2026 (Eastern time). For the orders placed during the sale that customers paid for, how many units of each product type did we sell, and what were the product sales of each type?

Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, test orders, gift cards and package protection. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping; products we gave free on such an order count at full price, with the free part as a discount. A set sold as one product counts as one unit of its own product type. Product sales are after discounts, before tax and shipping.

Answer with a JSON object with exactly these fields:
- "units_serums": units of Serums
- "units_moisturizers": units of Moisturizers
- "units_cleansers": units of Cleansers
- "units_sun_care": units of Sun Care
- "units_kits": units of Kits
- "sales_serums": product sales of Serums, in USD to the cent
- "sales_moisturizers": product sales of Moisturizers, in USD to the cent
- "sales_cleansers": product sales of Cleansers, in USD to the cent
- "sales_sun_care": product sales of Sun Care, in USD to the cent
- "sales_kits": product sales of Kits, in USD to the cent

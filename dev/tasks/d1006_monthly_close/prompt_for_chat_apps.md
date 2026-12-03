You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

Month-end for September 2026: can you pull our sales summary?

Sales are the orders placed in September 2026 (Pacific time) that customers paid for, as they were sold. Leave out cancelled orders entirely, including any refunds on them, and leave out test orders. An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever reached us, when its label was made, unless its items were sent again because it never left). Test orders are orders our own team placed to try the store, whether or not they went through a test payment. Orders our retail partners send us through their ordering app are paid on invoice: count them as paid, at their full total, although no payment is recorded on them. An order counts as paid if the customer paid anything for it, even if only its shipping; products we gave free on such an order count at full price, with the free part as a discount. Products means the goods we sell: not gift cards and not package protection. Count only items customers paid for.

Returns are the products (after discounts, before tax and shipping) that we refunded because the customer sent them back or because we never sent them, whether the money went back to the customer's original payment method or as store credit. Count each return in the month the money or credit went back to the customer, even if the order was placed in an earlier month. A swap for another item is not a return, and money given back without any product coming back or going unsent is not a return. If we refunded a product after sending it, count it as sent back unless the refund's note says it never arrived or the customer kept it. When we kept a return fee, count the returned products at their full value; the fee is not part of this report.

Answer with a JSON object with exactly these fields:
- "orders": number of orders placed in the month that customers paid for
- "gross_sales": products at full price before discounts, in USD to the cent
- "discounts": discounts on those products, as a positive number in USD to the cent
- "returns": returns booked in the month, in USD to the cent
- "net_sales": gross sales less discounts less returns, in USD to the cent
- "shipping": shipping charged on the month's orders after shipping discounts, in USD to the cent
- "gift_card_sales": gift cards sold on the month's orders, in USD to the cent

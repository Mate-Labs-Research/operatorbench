You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

I'm tying out our card processor's deposits for September 2026 against the bank statement. Take every payout that actually landed in our bank account during September 2026 (Mountain time) and break it down for me. A payout the bank rejected never landed; its money counts in whichever later payout delivered it.

Card sales are the full amounts charged to customers' cards, before fees. Split them by the day the order was placed (Mountain time): in September 2026, or earlier. Refunds are money paid back to customers' cards. Chargebacks are what customers' banks took back on disputed charges plus the processor's dispute fees, less anything returned to us on disputes we won. Report money taken out of the payouts as positive amounts, in USD.

Answer with a JSON object with exactly these fields:
- "deposited": the total of the payouts that landed in our bank account in September 2026, in USD to the cent
- "card_sales_from_month_orders": card sales in those payouts on orders placed in September 2026, in USD to the cent
- "card_sales_from_earlier_orders": card sales in those payouts on orders placed before September 2026, in USD to the cent
- "processing_fees": processing fees the processor kept on those card sales, in USD to the cent
- "refunds": refunds taken out of those payouts, in USD to the cent
- "chargebacks": chargebacks taken out of those payouts, net of money won back, in USD to the cent (negative if more came back than was taken)

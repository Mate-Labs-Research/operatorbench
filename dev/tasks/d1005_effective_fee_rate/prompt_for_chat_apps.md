You are an expert ecommerce operations analyst working for the store's leadership team.

The attached zip holds the store's own records as CSV files, with a README.md data dictionary. Work only from those files. Use your code tool to read and analyse them. Answer exactly what was asked, in the requested format: reply with the JSON object only.

What are card payments really costing us? Take every payment our card processor collected in September 2026, online or in person, going by the day the card was charged (Mountain time). Use the full amounts charged, before any refunds or chargebacks, and count only the processing fees the processor kept on those charges; dispute fees are a separate cost and don't belong here.

1. How much did we charge to cards, and what did those charges cost us in processing fees?
2. What is that as an effective rate: the fees as a percentage of the card charges?
3. How much of the card charges were on orders shipped outside the United States, where we're based?

Amounts in USD.

Answer with a JSON object with exactly these fields:
- "card_charges": the card charges, in USD to the cent
- "processing_fees": the processing fees on them, in USD to the cent
- "effective_rate_pct": the fees as a percentage of the card charges, to two decimals (2.95 means 2.95%)
- "card_charges_shipped_abroad": the card charges on orders shipped outside the United States, in USD to the cent

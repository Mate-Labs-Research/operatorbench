# Routine real-store split: key checks and adjudication log

Answer values are redacted: no numeric answer is published beside a task id, so the held-out keys stay secret. Field-level verdicts (upheld, corrected, both readings) are complete.

Every built task was solved independently, from its question and records alone, by two models from labs other than the
builder's: GPT-6.2 Astra (104 through the Codex CLI, 1 through the OpenAI API) and Gemini 4 Carbon (Mate API harness on Vertex AI). 17 Gemini checks
first stopped at the harness's 60-minute limit with no answer, because ten checks ran at once and the API slowed; they
were set aside (checks/_gemini_timelimit_round1/) and redone from scratch with four to eight workers, time lost to
provider retries not counted and a two-hour limit for checker runs. Every field either checker disputes goes to two
independent adjudicators (one starting from the records, one from the question's wording) and, where they differ, a
judge; each decides from the records whether the key, the checker, both readings or neither is right. A task whose
checks raised new disputes after an adjudication was adjudicated again (each round is listed). GPT-6.2 Astra was then
shown the evidence for the fields it disputed and asked again (33 through the Codex CLI, 1 through the OpenAI API). Checker runs are never reported as results.
All of this happened before any model was evaluated on the split.

Tasks built: 105 (dropped under Amendment 4 and replaced: r05, r43, r83, r105). Checkers agreeing on
every field: GPT-6.2 Astra 81, Gemini 4 Carbon 85. Tasks with a disputed
field adjudicated: 40. Fields whose key changed: 14. Fields where a second reading is now
accepted: 34 (held in the keys as 16 joint readings, accepted only as a whole, or as single-field
alternatives).

| task | family | checkers | adjudication | rebuttal |
|---|---|---|---|---|
| r01 | R1 | GPT-6.2 Astra: disputes returns, net_sales; Gemini 4 Carbon: agrees | adjudicators agree: returns: key upheld; net_sales: key upheld | GPT concedes all (Codex CLI) |
| r02 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r03 | R3 | GPT-6.2 Astra: disputes fully_sent_by_month_end, not_fully_sent_now; Gemini 4 Carbon: disputes not_fully_sent_now | judge: taken_within_2_business_days: both readings accepted (two values); fully_sent_by_month_end: both readings accepted (two values); not_fully_sent_now: key upheld | GPT holds: taken_within_2_business_days, fully_sent_by_month_end (Codex CLI) |
| r04 | R4 | GPT-6.2 Astra: disputes new_customers, returning_customers, new_customer_product_sales, returning_customer_product_sales; Gemini 4 Carbon: disputes new_customers, returning_customers | adjudicators agree: new_customers: key upheld; returning_customers: key upheld; new_customer_product_sales: key upheld; returning_customer_product_sales: key upheld | GPT concedes all (Codex CLI) |
| r06 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r07 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r08 | R1 | GPT-6.2 Astra: disputes orders, gross_sales, net_sales; Gemini 4 Carbon: agrees | adjudicators agree: orders: key upheld; gross_sales: key upheld; net_sales: key upheld | GPT concedes all (Codex CLI) |
| r09 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r10 | R3 | GPT-6.2 Astra: disputes fully_sent_by_month_end; Gemini 4 Carbon: agrees | adjudicators agree: taken_within_2_business_days: both readings accepted (two values); fully_sent_by_month_end: key upheld | GPT holds: taken_within_2_business_days, fully_sent_by_month_end (Codex CLI) |
| r11 | R4 | GPT-6.2 Astra: disputes new_customers, new_customer_product_sales; Gemini 4 Carbon: disputes new_customers, new_customer_product_sales | adjudicators agree: new_customers: key upheld; new_customer_product_sales: key upheld | GPT concedes all (Codex CLI) |
| r12 | R5 | GPT-6.2 Astra: disputes for_products_returned_or_never_sent; Gemini 4 Carbon: agrees | adjudicators agree: for_products_returned_or_never_sent: key upheld | GPT concedes all (Codex CLI) |
| r13 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r14 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r15 | R1 | GPT-6.2 Astra: disputes gross_sales, discounts, returns, net_sales; Gemini 4 Carbon: agrees | judge: gross_sales: key upheld; discounts: key upheld; returns: key corrected; net_sales: key corrected | GPT concedes all (Codex CLI) |
| r16 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r17 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r18 | R4 | GPT-6.2 Astra: disputes new_customers, returning_customers, new_customer_product_sales, returning_customer_product_sales; Gemini 4 Carbon: disputes new_customers, returning_customers, new_customer_product_sales, returning_customer_product_sales | judge: new_customers: key upheld; returning_customers: key upheld; new_customer_product_sales: key upheld; returning_customer_product_sales: key upheld | GPT concedes all (Codex CLI) |
| r19 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: for_products_returned_or_never_sent: both readings accepted (two values) | GPT holds: for_products_returned_or_never_sent (Codex CLI) |
| r20 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r21 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r22 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r23 | R2 | GPT-6.2 Astra: disputes top_five_states, all_other_states, total; Gemini 4 Carbon: disputes top_five_states, all_other_states, total | round 1, adjudicators agree: top_five_states: key upheld; all_other_states: key upheld; total: key upheld / round 2, judge: top_five_states: both readings accepted (two maps); all_other_states: both readings accepted (two values); total: both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r24 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: fully_sent_by_month_end: both readings accepted (two values); not_fully_sent_now: both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r25 | R4 | GPT-6.2 Astra: disputes new_customers, new_customer_product_sales; Gemini 4 Carbon: agrees | adjudicators agree: new_customers: key upheld; new_customer_product_sales: key upheld | GPT concedes all (Codex CLI) |
| r26 | R5 | GPT-6.2 Astra: disputes to_original_payment_method, as_store_credit_or_gift_card, for_products_returned_or_never_sent; Gemini 4 Carbon: disputes for_products_returned_or_never_sent | judge: to_original_payment_method: key upheld; as_store_credit_or_gift_card: key upheld; for_products_returned_or_never_sent: key corrected | GPT concedes all (Codex CLI) |
| r27 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r28 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r29 | R1 | GPT-6.2 Astra: disputes gross_sales, discounts, net_sales; Gemini 4 Carbon: disputes returns, net_sales | judge: gross_sales: key upheld; discounts: key upheld; returns: both readings accepted (two values); net_sales: both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r30 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r31 | R3 | GPT-6.2 Astra: disputes taken_within_2_business_days, fully_sent_by_october_31; Gemini 4 Carbon: disputes taken_within_2_business_days, fully_sent_by_october_31 | adjudicators agree: taken_within_2_business_days: key upheld; fully_sent_by_october_31: key upheld | GPT concedes all (Codex CLI) |
| r32 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r33 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r34 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r35 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: collected_total: both readings accepted (two values); collected_other_providers: both readings accepted (two values); refunds_paid_back: both readings accepted (two values); net_collected: both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r36 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes gross_sales, discounts, net_sales | round 1, adjudicators agree: returns: both readings accepted (two values); net_sales: both readings accepted (two values) / round 2, adjudicators agree: gross_sales: key upheld; discounts: key upheld; returns: both readings accepted (two values); net_sales: both readings accepted (two values) | GPT holds: returns, net_sales (Codex CLI) |
| r37 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes all_others, total | judge: top_five: both readings accepted (two maps); all_others: key corrected and both readings accepted (two values); total: key corrected | GPT concedes all (Codex CLI) |
| r38 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r39 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r40 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r41 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r42 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r44 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes returns, net_sales | adjudicators agree: returns: both readings accepted (two values); net_sales: both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r45 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r46 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r47 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r48 | R5 | GPT-6.2 Astra: disputes money_back_for_products_returned_or_never_sent; Gemini 4 Carbon: disputes money_back_for_products_returned_or_never_sent | judge: money_back_for_products_returned_or_never_sent: key corrected | GPT concedes all (Codex CLI) |
| r49 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r50 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes card_processor_collected, net_collected | judge: card_processor_collected: both readings accepted (two values); net_collected: both readings accepted (two values) | not asked (Gemini-only dispute) |
| r51 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: returns: both readings accepted (two values); net_sales: both readings accepted (two values) | GPT holds: returns, net_sales (Codex CLI) |
| r52 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r53 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes orders_not_fully_sent_at_now | adjudicators agree: orders_not_fully_sent_at_now: both readings accepted (two values) | not asked (Gemini-only dispute) |
| r54 | R4 | GPT-6.2 Astra: disputes new_customer_product_sales; Gemini 4 Carbon: agrees | adjudicators agree: new_customer_product_sales: key upheld | GPT concedes all (Codex CLI) |
| r55 | R5 | GPT-6.2 Astra: disputes money_back_total, as_store_credit_or_gift_card, orders_with_money_back; Gemini 4 Carbon: agrees | adjudicators agree: money_back_total: key upheld; as_store_credit_or_gift_card: key upheld; orders_with_money_back: key upheld; for_products_returned_or_never_sent: both readings accepted (two values) | GPT holds: for_products_returned_or_never_sent (Codex CLI) |
| r56 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r57 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r58 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes gross_sales, discounts, net_sales | adjudicators agree: gross_sales: key upheld; discounts: key upheld; net_sales: key upheld | not asked (Gemini-only dispute) |
| r59 | R2 | GPT-6.2 Astra: disputes top_five_states, all_other_states, total; Gemini 4 Carbon: disputes top_five_states, total | round 1, adjudicators agree: top_five_states: key upheld; all_other_states: key upheld; total: key upheld / round 2, judge: top_five_states: both readings accepted (two maps); all_other_states: key upheld; total: both readings accepted (two readings) | GPT concedes all (Codex CLI) |
| r60 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | judge: fully_sent_by_month_end: key corrected; not_fully_sent_now: key corrected and both readings accepted (two values); taken_within_2_business_days: key corrected and both readings accepted (two values) | GPT concedes all (Codex CLI) |
| r61 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r62 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r63 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes partner_code_paid_orders, partner_code_amount_off | adjudicators agree: partner_code_paid_orders: key upheld; partner_code_amount_off: key upheld | not asked (Gemini-only dispute) |
| r64 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r65 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r66 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r67 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r68 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r69 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r70 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r71 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes collected_card_processor, collected_total, refunded | adjudicators agree: collected_card_processor: both readings accepted (two values); collected_total: both readings accepted (two values); refunded: both readings accepted (two values) | not asked (Gemini-only dispute) |
| r72 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: shipping: key corrected | GPT concedes all (Codex CLI) |
| r73 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r74 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r75 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r76 | R5 | GPT-6.2 Astra: disputes for_products_returned_or_never_sent; Gemini 4 Carbon: agrees | adjudicators agree: for_products_returned_or_never_sent: key upheld | GPT concedes all (Codex CLI) |
| r77 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r78 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r79 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees | adjudicators agree: returns: key corrected; net_sales: key corrected | GPT concedes all (Codex CLI) |
| r80 | R2 | GPT-6.2 Astra: disputes top_five_states, total; Gemini 4 Carbon: agrees | adjudicators agree: top_five_states: key upheld; total: key upheld | GPT concedes all (Codex CLI) |
| r81 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r82 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r84 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r85 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r86 | R1 | GPT-6.2 Astra: disputes returns, net_sales; Gemini 4 Carbon: disputes returns, net_sales | adjudicators agree: gross_sales: key corrected; discounts: key corrected; returns: key upheld; net_sales: key upheld | GPT concedes all (Codex CLI) |
| r87 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r88 | R3 | GPT-6.2 Astra: disputes taken_within_2_business_days; Gemini 4 Carbon: agrees | adjudicators agree: taken_within_2_business_days: key upheld | GPT concedes all (Codex CLI) |
| r89 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r90 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r91 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r92 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r93 | R1 | GPT-6.2 Astra: disputes returns, net_sales; Gemini 4 Carbon: agrees | adjudicators agree: returns: key upheld; net_sales: key upheld | GPT concedes all (Codex CLI) |
| r94 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r95 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r96 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r97 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r98 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r99 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r100 | R1 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: disputes returns, net_sales | adjudicators agree: returns: key upheld; net_sales: key upheld | not asked (Gemini-only dispute) |
| r101 | R2 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r102 | R3 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r103 | R4 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r104 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r106 | R7 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r107 | R5 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |
| r108 | R5 | GPT-6.2 Astra: disputes for_products_returned_or_never_sent; Gemini 4 Carbon: agrees | adjudicators agree: for_products_returned_or_never_sent: key upheld | GPT concedes all (OpenAI API) |
| r109 | R6 | GPT-6.2 Astra: agrees; Gemini 4 Carbon: agrees |  | |

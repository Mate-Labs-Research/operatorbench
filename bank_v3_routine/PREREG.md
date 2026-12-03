# CommerceBench real-store routine split: pre-registration

Written and hashed on 2 December 2026, before any store was drawn, any task was built or any model was run.

## Purpose

The held-out real-store split (10 tasks) was hardened against Gemini 4 Carbon: tasks were kept only if it failed them.
This split measures ordinary month-end work on real stores with no model in the loop: stores, month and question family
are drawn by the rule below, and no task is kept or dropped because of any model's answer.

## Eligible stores

From `stores.csv` (the 668 connected stores profiled over 90 days), a store is eligible if all hold:
1. `last_order` on or after 2026-11-20 (the store is active);
2. `orders_90d` between 1,500 and 60,000 inclusive (the month fits a 40 MB pack and is not trivially small);
3. its `merchant_id` is not referenced anywhere in `mining/` or `questions/` (no store used in earlier work).

## Draw

1. Sort eligible stores by `merchant_id`.
2. `seed = int(sha256(<this file's bytes>)[:16], 16)`; shuffle the sorted list with Python's `random.Random(seed).shuffle`.
3. Walk the shuffled list. Assign families in this fixed cycle: R1, R2, R3, R4, R5, R6, R7, R1, R2, ... until each family
   has 6 tasks (42 tasks, 42 different stores).
4. A drawn store is skipped for its family, and the walk moves to the next store, only if the family's quantity is
   undefined for that store-month, decided from the records before any model runs: R2 no tax charged in the month;
   R3 no carrier scan events at all in the month; R6 fewer than three discount codes used in the month;
   R7 no payment recorded in the month. Every skip is logged with its reason.

## Month and time

October 2026 in the store's own time zone. Records are exported as of 12:00 UTC on 1 December 2026; "now" is that
moment. Amounts are in the store's own currency, to the cent.

## Families (question wording is fixed; the builder fills only the bracketed parameters)

- R1 Month-end sales summary: orders placed in [month] that customers paid for; products (not gift cards, package
  protection, tips); gross at full price, discounts, returns counted in the month the money or store credit went back
  to the customer regardless of the order month (exchanges and money back with no product returned or left unsent are
  not returns), net sales, shipping charged after shipping discounts, gift cards sold. Cancelled and test orders left out.
- R2 Sales tax: tax customers paid on orders placed in [month], by shipping [state/province], less tax given back on
  refunds made by [Nov 30]; the [five] jurisdictions with the most tax, all others combined, and the total.
- R3 Shipping speed: of paid orders placed in [month] that needed shipping, how many had a parcel first taken by a
  carrier within [2] business days, how many were fully sent by the month's end, and how many were still not fully
  sent at "now". A parcel counts as taken when the carrier recorded it in transit or delivered.
- R4 New and returning customers: of paid orders placed in [month], how many customers placed their first paid order
  with the store in [month], how many had paid for an earlier order, and product sales (after discounts, before tax
  and shipping) from each group in [month].
- R5 Money back: money that actually went back to customers in [month] on refunds, to the original payment method and
  as store credit or gift card, the number of orders it went back on, and how much of it was for products returned or
  never sent.
- R6 Discount codes: for the three codes used on the most paid orders placed in [month], the paid orders on which each
  was used and how much the code itself took off.
- R7 Money collected: money actually collected from customers in [month] (counted when collected, not when ordered),
  through the card processor, through other payment providers, and recorded by hand; a payment typed in by staff counts
  only if the customer really paid; money paid back in refunds in [month]; and net money collected.

Every question states the time zone, the currency, how cancelled and test orders are treated, and "as of now" where it
matters. The builder may add one closing sentence where the store's records allow two business readings, in operator
language, and must record it in the derivation.

## Keys and checks

Each task is built to `BUILD_STANDARD.md` (pack, de-identification, solve.py, derivation) by a Claude Opus 5.5 builder.
A GPT-6.2 Astra checker (Codex CLI, ultra reasoning) then derives the answer independently from `question.md` and
`pack/` alone, without the key. Fields that disagree are adjudicated from the evidence by a third agent that sees both
derivations. A task is dropped only if the adjudicator finds that two answers are defensible under the wording; the
number of dropped tasks and the reasons are reported. All keys, questions and packs are then frozen with salted SHA-256
commitments before any evaluation run. No key changes after an evaluation run without voiding that task's scores.

## Evaluation

Every model in the paper runs every task in this split under the published harnesses, with the same number of runs per
task, and the split is reported in full: task-level solve rate, run-level solve rate, field accuracy, and dollar error.

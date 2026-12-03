# Builder brief: CommerceBench V1 routine real-store split (r01–r42, and r43 onward under Amendment 2b)

You build ONE task of the routine real-store split. Read, in this order:
1. `README_DATA.md` (warehouse access, privacy rules, cost rules). Hard rules.
2. `BUILD_STANDARD.md` (folder layout, pack, de-identification, key, derivation). Follow it.
3. `bank_v3_routine/PREREG.md`, `PREREG_AMENDMENT_1.md`, `PREREG_AMENDMENT_2.md`,
   `PREREG_AMENDMENT_2b.md`, `PREREG_AMENDMENT_3.md` and `PREREG_AMENDMENT_4.md` (why this split exists, the family wording, the staging-shop
   exclusion, the extension, and the definitions every question states).
4. `harness/packlib.py` (pull_orders, Pack, pii_scan). Do not edit it.

Your task line (store, family) is in `bank_v3_routine/DRAW.json` under `draws` for r01–r42, in
`bank_v3_routine/DRAW_EXT.json` under `draws` for r43–r106, or in `bank_v3_routine/DRAW_REPL.json` under
`replacements` for r107 and later (replacements under Amendment 4), matched by your task id. Work only in
`bank_v3_routine/tasks/<task id>/` (create it). Do not open other tasks' folders, `questions/`, `bank_v1/` or any model
run folders.

## What is different from the earlier hard builds

- **No trap engineering.** This split measures ordinary month-end work. Do not choose, add, remove or reword anything to
  make the task harder or easier. Ask the family's question about October 2026 for this store and compute the true
  answer from the records, whatever they contain. A month with nothing unusual in it is a valid task.
- **Wording is fixed.** Use the family's wording from PREREG.md, written as one clear request from a founder or finance
  lead (about 80–220 words before the answer format). Fill only the parameters: month (October 2026), the store's time
  zone (state it, e.g. "US Eastern time"; choose it from evidence such as the store's home region and order-hour
  pattern, and record the evidence), the currency (the store's own), the jurisdictions (R2: the five with the most tax,
  then "all others" and a total), the codes (R6: the three codes on the most paid orders, named in the question as a
  filled-in parameter, never asked for as a graded field; de-identify a code that names the brand, consistently in the
  pack and the question) and the shipping window (R3: 2 business days, Mon–Fri). You may
  add at most one closing sentence where this store's records allow two business readings; record it in the derivation.
- **The true answer counts every mechanism that is really there.** Look for, and handle as the business rule in the
  question says: payments typed in by staff that are not money (for example to mark a free replacement or reship as
  paid), card approvals that lapsed uncollected, refunds whose transaction failed, exchanges recorded as refunds,
  items added after checkout and charged separately or declined, labels printed but never scanned by a carrier, lines
  marked fulfilled that never shipped, sets recorded as component pieces, imported or late-synced orders whose record
  date is not the order date, test orders, price adjustments recorded as refunds, staff edits, and the store's own time
  zone. Document each one you find, with counts and a few example order names from the pack, in the derivation, and
  how much it moves each field.
- **The status-trusting answer.** `key/naive.py` must compute the answer a careful analyst would get by trusting the
  platform's statuses and summary columns (financial status, fulfillment status, current totals, refund records,
  customer order counts). Report which fields it gets wrong. It is fine, and expected, that for some tasks it gets
  every field right.

## Pack scope

Scope the pack as a real export would be: every order of the store created from 2026-09-01 to 2026-11-30 (UTC), plus
what the family needs to be self-sufficient, documented in `key/meta.json`:
- R4 needs customers' earlier orders: include every order of the store back to its first order if the pack stays under
  40 MB; otherwise every order of every customer who ordered in October, across all time, plus all Sep–Nov orders.
- R5 and R7 need refunds and payments made in October on older orders: widen the window back to 2026-03-01.
Never hand-pick only the orders that matter.

## Lessons from the first cross-family checks

An independent GPT-6.2 Astra solver re-derives every task from `question.md` and `pack/` alone; each field where it
differs from your key is adjudicated against the records. Most disagreements so far came from a term the question left
open (for example "paid orders" read as the platform's Paid status, which pulls in free staff and sample orders). Use
the family's wording, and where this store's records really do allow two business readings that change a graded field,
spend the one allowed closing sentence on the reading that changes the most money. Record in the derivation the other
readings you considered and what each would give.

Readings that adjudication has found open in more than one store so far. If your store has one, settle it in the
question with a stated definition consistent with the family wording (Amendment 3) or the closing sentence, and record
the other reading's value in the derivation:
- goods given free (100% "gift" discount) where the customer still paid real money for shipping: paid order or gift;
- partner or wholesale purchase orders marked Paid with no payment recorded (invoiced): paid or not;
- point-of-sale till sales still flagged as needing shipping, and fulfillments with no carrier and no tracking number
  (till handovers, in-store exchange lines): needed shipping or not, a parcel or not;
- labels fulfilled with a tracking number that no carrier ever scanned: sent or not (R3);
- refunds given after a customer asked to return a delivered item that was never marked received: return or money back;
- Shop Cash and other platform-funded credits spent at checkout or put back on refunds: money collected or paid back;
- two refunds on one order where a note says one was a mistake: which one is the return.

## Finishing

When the task is complete, honest and `key/solve.py` reproduces `key/answer_key.json` from `pack/` alone, create the
empty file `key/.built` as your very last action. That file starts the cross-family check. If the task cannot be built
honestly, do not create it: write `key/CANNOT_BUILD.md` with the reason instead.

## Report

When done, reply in under 250 words: task id, family, store currency and time zone, the graded fields and their true
values, the mechanisms found and how much each moved the answer, which fields the status-trusting answer gets wrong,
the pack size, and anything you could not verify or any wording risk. If the task cannot be built honestly (for
example the records cannot support a unique answer), say so plainly instead of shipping it.

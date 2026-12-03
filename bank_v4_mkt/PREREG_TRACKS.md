# CommerceBench V1 real-data families: pre-registration

Status: FINAL (3 December 2026). Hashed in `PREREG_TRACKS.sha256` before the draw. No unit had been drawn, no pack
built and no model run on any family in this file when it was hashed.

## 1. What this fixes

CommerceBench V1 adds 20 real-data families to the routine split (`bank_v3_routine/PREREG.md`, Amendments 1 to 4).
Each family is one fixed question with bracketed parameters, filled by rule from one drawn unit (a store, brand,
network program, network, holdout test, campaign split, campaign or page), and answered from a pack of that unit's
de-identified records. Before any draw, this file fixes:
- the shared definitions (section 3) and the network table (section 4);
- each family's wording, graded fields, types and tolerances, unit, eligibility, pack and mechanisms (section 5);
- the eligible units and the rules that produced them (section 6, files in `eligible/`);
- pack contents and de-identification (section 7);
- the draw through one global ledger (section 8);
- the build, check, adjudication, drop and freeze procedure (section 9);
- the condition each family ships under (section 10) and the reporting rules (section 11).

It follows `CRITIQUE.md` (verdicts, replacement wording, shared definitions, ledger, pack rules and final set) except
where a meaning verified in `vendor_semantics/` forced a change. Section 12 lists every change and its reason. Section
13 lists every meaning that could not be verified and how the wording closes it. No field was dropped and no family's
key became unknowable, so all 20 families of the critique's final set remain.

## 2. The families

| Track | Id | Family | Tasks | Unit | Eligible units | Ships under (section 10) |
|---|---|---|---|---|---|---|
| Cashback and affiliate (47) | F1 | Commission close | 10 | network program x October 2026 | 268 programs, 9 networks | network counsel |
| | F2 | Accrual at close against now | 10 | network program x October 2026 (no digidip) | 218 programs, 8 networks | network counsel |
| | F3 | Click-throughs to credited orders | 10 | network program x October 2026 | 205 programs, 8 networks | network counsel; Chrome Web Store counsel |
| | F5 | Brand cashback decisions | 10 | partner-brand x October 2026 | 83 brands | store consent |
| | F6 | Cashback margin on network purchases | 7 | network x award month, Jul to Oct 2026, one per network | 25 network-months, 7 networks | network counsel; Chrome Web Store counsel |
| Marketing and experiments (67) | EG1 | Brand holdout readout | 8 | holdout test or one month of it, one per brand | 10 units, 8 brands | store consent; identity-vendor counsel |
| | M2 | Split-test readout | 9 | finished Customer.io split | 9 splits, 9 campaigns | privacy-policy read |
| | K1 | the flow platform flows month-end | 10 | brand x October 2026 | 158 brands | the flow platform terms; brand consent |
| | K2 | Top flows | 10 | brand x October 2026 (K1's list) | 158 brands | the flow platform terms; brand consent |
| | K3 | Flows started by Mate's shopper signals | 10 | brand x October 2026 | 24 brands | the flow platform terms; brand consent |
| | M1 | Lifecycle campaign month-end | 10 | Customer.io campaign x US Eastern month, one per campaign | 51 units, 29 campaigns (24 after M2) | privacy-policy read |
| | M3 | Mate's targeting emails for a brand | 10 | brand x October 2026 | 187 brands | store consent; identity-vendor counsel |
| Identity and fraud (30) | IF4 | New-customer offer used again | 10 | store x October 2026 | 53 stores | store consent |
| | IF5 | Fraud review | 10 | store x October 2026 | 38 stores | store consent |
| | IF6 | Mate codes used by someone else | 10 | store x October 2026 | 30 stores | store consent; Fingerprint and identity-vendor counsel |
| Journeys and search (50) | J1 | Site search report | 10 | store x October 2026 | 72 stores | store consent |
| | J2 | Search and sales | 10 | store x October 2026 (J1's list) | 72 stores | store consent |
| | J3 | Checkout drop-off | 10 | store x October 2026 | 111 stores | store consent; Fingerprint counsel |
| | J4 | Email and SMS sales | 10 | store x October 2026 | 86 stores | store consent; Fingerprint counsel |
| | J6 | Organic search page | 10 | Mate coupon page x October 2026 | 163 pages | Google's terms only |
| **Total** | | 20 families | **194** | | | |

EG1 and M2 (the experiments families, 17 tasks) are reported inside "Marketing and experiments" (67 tasks), as the
critique asks. Synthetic-only families (not drawn here): IF2, IF7, J5, J7, EG5, EG6. Dropped for V1 (critique
section 1): F4, EG2, EG3, EG4, EG7, IF1, IF3, D1.

## 3. Shared definitions

Each definition is written into every question that relies on it, in the words below. The paper states that D3 is
narrower than the routine split's cancelled-order definition.

- **D1 Export moment.** "Now" is 12:00 UTC on 1 December 2026, and packs hold records up to then, except K1 to K3:
  the flow platform rows are upserted and cannot be rewound, so K packs are as of the export (last refresh 21:30 UTC on
  2 December 2026) and K questions say "as they stand in this export".
- **D2 Shopper visit (J1 to J4).** "Leave out visits our analytics marks as automated traffic, except that a visit in
  which an order was placed always counts." The mark is the visit-level flag as exported. The orders that override it
  are those D3 keeps.
- **D3 Orders left out.** "Leave out test orders and orders we cancelled": an order is left out if the export marks it
  as a test or gives it a cancellation time, as of now. IF5 selects orders by their cancellation reason (fraud) and
  leaves out test orders only.
- **D4 Product sales (J2, J4).** "Product sales: the price of an order's products after every discount applied to
  them, before tax and shipping, as placed. Gift cards, package or shipping protection, and tips are not products."
  EG1 states its own net-sales definition (section 5.6).
- **D5 Money.** "Amounts in [currency] to the cent. Convert each amount at full precision at the rate in the rates
  file for its date in [the question's time zone], and round only the final figures." Percentages and ratios are
  given to two decimals.
- **D6 Store time zone.** The question names the store's time zone in plain words with its IANA name (for
  example "US Eastern time, America/New_York"). Eligibility rule S5 (section 6.1) checks the setting against the
  store's order hours.
- **D7 Credited.** Cashback is credited when it is "credited to the shopper's Checkmate account": a wallet credit
  recorded by Mate, not cash.
- **D8 Monthly close rules (F1, F2, F3, F6).** Written word for word into each of these questions, followed by the
  network's sentence from section 4:

  > An order is one order number in the report: lines or entries that share an order number are one order, and where
  > the report gives no order number each transaction is one order. A transaction belongs to the program its latest
  > version shows, and stands as its version in our latest pull of it. An entry or line with a negative commission that
  > the network does not show as reversed, declined, denied, rejected, cancelled, deleted or non-commissionable is a
  > correction to the order with the same order number, whatever date it carries; a correction is never an order, and
  > one whose order has no other entry in this export counts in the month of its own date. Every other entry or item is
  > an original entry. Net commission is the latest commission on each original entry or item, counting those the
  > network now shows as reversed, declined, denied, rejected, cancelled, deleted or non-commissionable as zero, plus
  > every correction. Gross commission is, for each original entry or item, the highest commission the network has
  > shown for it in this export, counting any amount the report gives as its original or pre-amendment commission, or
  > zero if it never showed more than zero. Taken back is gross less net, as a positive amount: it covers every
  > reversal, decline, denial, rejection and cancellation, every cut to an entry's commission, and every correction.

- **D9 Customer.io engagement (M1, M2, and M3's Customer.io emails).**

  > An email counts as opened if Customer.io recorded an open for it that it did not flag as prefetched (an open it
  > attributes to a machine, such as a mail provider's image prefetching, a privacy proxy or a security scanner), or a
  > click it did not flag as machine. An open flagged as proxied counts unless it is also flagged as prefetched, and an
  > open flagged as synthetic (one Customer.io adds because a click arrived first) counts only through its click. An
  > email counts as clicked if it has a click Customer.io did not flag as machine, on any tracked link, including
  > preference and unsubscribe links.

  The fields are called "opened" and "clicked", never "by a person": Customer.io's documentation does not support
  reading an unflagged open as a person's open (vendor_semantics/messaging.md 1.3).
- **D10 The flow platform's counts (K1 to K3).** Delivered is the flow platform's delivered count (for a text: no failure reported, which
  includes texts the carrier never confirmed). Recipients is the flow platform's recipients count (delivered plus bounced and
  failed sends; a count of messages, not people). Orders are the orders the flow platform credits (its conversions), not buyers.
  Revenue is the order value the flow platform credits, before any refund. "A flow sent something if the flow platform counted at least one
  recipient for it in the month, on any channel." Days are "the month's days as the flow platform dates them".
- **D11 Mate-side months (M1 to M3).** Months are US Eastern time, cut on the time this export gives each event
  (UTC converted to America/New_York, which moves from EDT to EST on 1 November 2026).

## 4. Network table (F1, F2, F3, F6)

Filled from each network's documentation and the record checks in `vendor_semantics/networks_a.md`, `networks_b.md`
and `networks_c.md`. "Order date" is the date October is cut on in F1 and F2 (as the report writes it, with no
conversion) and the date for currency conversion. "Close" is F2's close (section 5.2). "F3 zone" is the zone the F3
pack's `program.csv` and README give for the order times.

| Network | Transaction and order | Order date | Commission and sale amount | Void (counts as zero in net) | Confirmed (final) | Close (UTC, 1 Nov 2026) | F3 zone |
|---|---|---|---|---|---|---|---|
| Impact | action `Id`; no order number in this export (`Oid` blank), so each action is one order, ids starting `M.` included | `EventDate` as written (offset in each value; -07:00 in October) | `Payout`, `Amount`; `IntendedPayout` is the original payout (pre-amendment amount for gross) | `REVERSED` | `APPROVED` | 07:00 (US Pacific) | the offset written in each date |
| Rakuten | SKU line `etransaction_id`; order `order_id` | `transaction_date` as written (labelled GMT+0000, UTC) | `commissions`, `sale_amount`, each in the line's `currency` | none (cancellations are negative lines) | lines shown `Locked` | 00:00 (UTC) | UTC |
| CJ | `commissionId`; order `orderId` | `eventDate` (UTC) | `pubCommissionAmountUsd`, `saleAmountUsd` | none (corrections are negative entries) | `locked`, `closed` (corrections in those statuses included) | 00:00 (UTC) | UTC |
| Awin | transaction `id`; no order number (`orderRef` blank) | `transactionDate` (UTC as pulled) | `commissionAmount`, `saleAmount`, each in its own currency; `oldCommissionAmount` is the pre-amendment amount | `declined`, `deleted` (they keep their commission) | `approved` | 00:00 (UTC) | UTC |
| FlexOffers | `transactionKey`; order `orderNumber` | `eventDate` as written (no zone marker) | `commission`, `saleAmount`, in `currency` | `Cancelled`, `Non-commissionable` | `Approved` | 04:00 (US Eastern) | measured per program (rule F3-Z) |
| Pepperjam | `transaction_id`; order `order_id` (one transaction each) | `date` as written (no zone marker) | `commission`, `sale_amount` (USD) | none (reversals are cuts in place) | `locked`, `delayed`, `paid` | 04:00 (US Eastern) | measured per program (rule F3-Z) |
| Partnerize | conversion `conversion_id`, items `conversion_item_id`; order `conversion_reference` | `conversion_time` as written (UTC as delivered) | sums over items of item commission and item value, in the conversion's `currency` | item or conversion `rejected` | items `approved` | 00:00 (UTC) | UTC |
| AvantLink | `AvantLink Transaction Id`; order `Order Id` | the `SALE` entry's `Transaction Date` as written (US Mountain, no marker) | `Total Commission`, `Transaction Amount` (parentheses mean negative; USD) | none (adjustments are negative entries) | `Available`, `Paid: <date>` | 06:00 (US Mountain) | US Mountain (UTC-6 in October) |
| digidip | transaction `id`; order `order_id` (blank on pay-per-click and some sale rows) | `date_timestamp` (Unix seconds) read in UTC | `commission_amount`, `price_amount`, in `currency` | `denied` | `validated`, `received`, `payment processing`, `paid` | not in F2 | not in F3 |

Network sentences, written into F1, F2, F3 and F6 questions after D8 (and the final-status phrase F1 uses):

| Network | Sentence | F1 "[final statuses]" phrase |
|---|---|---|
| Impact | (none) | approved |
| Rakuten | "Count each line once, whatever its event flag; a line with a negative amount is a cancellation, and each line's commission is in that line's currency." | locked (only advertisers in Rakuten's order-locking programme ever show this, and the feed updates it late) |
| CJ | (none: D8 covers corrections) | locked or closed |
| Awin | "Every Awin transaction is one order except those of type Bonus, which count as commission but are not orders and have no sale amount." | approved |
| FlexOffers | "Instead of its version in our latest pull, a FlexOffers transaction stands as its version with the latest modification date FlexOffers gives, and among versions with the same modification date, the one we pulled last; rows with status Bonus count as commission but are not orders and have no sale amount." | approved |
| Pepperjam | "Entries of type bonus or click count as commission but are not orders and have no sale amount." | locked, delayed or paid (delayed means the commission has locked but the advertiser has not yet paid the network) |
| Partnerize | "A conversion's commission and sale amount are the sums over its items; an item shown as rejected counts as zero, a conversion shown as mixed is not reversed in itself, and each amount is in the currency on its own row." | approved (per item) |
| AvantLink | "A bonus entry counts as commission in the month of its own date but is not an order and has no sale amount; an adjustment, cancellation, fraud, refund or return entry counts against the order with the same order number, whatever its own date; a sale made with a restricted code is an order with no commission." | available or paid (the merchant has paid AvantLink for it) |
| digidip | "Pay-per-click earnings count as commission in the month of their own date but are not orders and have no sale amount; digidip's order date is its Unix timestamp, read in UTC." | validated, received, payment processing or paid |

README notes per network (stated as data facts, never as traps):
- **Impact:** pulls filter on each action's last-update time; a modified action shows `PENDING`; `ClearedDate` marks
  payment and is not used by any field.
- **Rakuten:** the file is Rakuten's Events API feed, which Rakuten calls directional; it shows base commission and no
  later commission change other than cancellations. Mate keeps one record per line per pull, so the event flag says
  nothing about the line. A preliminary event the advertiser later dropped stays as a positive line. Cancellations
  posted more than about 100 days after an order fall outside our pulls. Lock status exists only for advertisers in
  Rakuten's Enhanced Order Locking programme (`#N/A` for others; blank on pulls before 31 October 2025).
- **CJ:** CJ's own original-or-correction flag is not in this export; in it, corrections carry the order number and
  event date of the original. The export holds the network data as our pulls received it.
- **Awin:** declined and deleted transactions usually keep the commission they last showed; `oldCommissionAmount`
  holds the amount before an amendment.
- **FlexOffers:** FlexOffers documents no time zone for its dates; `program.csv` gives the zone measured by rule F3-Z.
  Some transaction keys alternate between versions from pull to pull.
- **Pepperjam:** Ascend reports in US Eastern time; `program.csv` gives the zone measured by rule F3-Z (one October
  program writes UTC).
- **Partnerize:** conversion-level commission and value include rejected items.
- **AvantLink:** dates are US Mountain time with no marker; adjustment entries are dated when entered; entries of a
  program that goes inactive stop being re-pulled.
- **digidip:** every time is given twice, as Unix seconds (the time) and as an ISO string on a 12-hour clock without
  AM or PM (its date is right); some merchants' order times carry an upstream network's local time.
- **All:** what a pull is (hourly runs with a 72-hour look-back and a daily 09:00 UTC run), and that a version row is
  one distinct state of a transaction with the first and last time we pulled it.

**Rule F3-Z (zone of FlexOffers and Pepperjam order times).** For each program, take its transactions whose order
date as written falls in October 2026 and that carry our click reference, and the minutes from our click to the order
time read as UTC. Bucket them: 0 hours (-10 to +49 minutes), 4 hours (-250 to -191) and 5 hours (-310 to -251). If at
least 60% of the bucketed transactions fall in one bucket, the zone is UTC, US Eastern (UTC-4 throughout October) or
UTC-5 respectively; otherwise the program is "mixed" and not eligible for F3 (`prereg_sql/p06_f3_program_zones.csv`;
no eligible program is mixed).

## 5. Families

Wording is fixed. Only bracketed parameters change, filled by the rule given with each family. A bracketed definition
([D2], [D4], [D5], [D8], [D9], [D11], [network sentence]) stands for that definition's text, written into the question
word for word. [store time zone] is named as D6 says, and [currency] is the store's currency. Every question ends
with the answer format: a JSON object with exactly the graded fields, each with its type, unit and rounding
(BUILD_STANDARD). Tolerances: money 0.01 absolute; percent 0.01; int exact; numbers as stated; maps need the exact key
set with each value at its type's tolerance; lists are ordered and compared element by element.

Each mechanism is labelled **B** (business or platform behaviour) or **A** (Mate collection artifact). Family scores
are reported with the A-driven fields marked (section 11). The naive solver named per family is the status-trusting
answer run on every drawn task.

### 5.1 F1 Commission close (Mate finance lead)

> I'm closing October for our [network] program with [Advertiser A]. From the network's report data in this export
> (pulled up to 12:00 UTC on 1 December 2026), tell me what we earned on orders placed in October 2026, taking each
> order's date exactly as the network's report writes it, with no time-zone conversion. [D8] [network sentence] I need:
> how many October orders still earn us commission (net commission above zero as things stand); the gross commission;
> how much has since been taken back; the net commission as things stand; how much of the net the network has
> confirmed, meaning the net on entries and items it now shows as [final statuses], corrections included; and our
> effective commission rate: the net commission on the orders that still earn it, as a share of the sale amount the
> network now shows for those orders (the latest sale amount on each of their original entries or items, counting the
> same ones as zero as for net commission, plus the sale amounts on corrections). Amounts in US dollars to the cent:
> convert each amount at full precision at the rate in the rates file for the order's date as the report writes it,
> and round only the final figures.

Parameters: [network] and [Advertiser A] (neutral label) from the unit; [network sentence] and [final statuses] from
section 4.

| Field | Type |
|---|---|
| `orders_earning` | int |
| `gross_commission` | money, USD |
| `taken_back` | money, USD, positive |
| `net_commission` | money, USD |
| `confirmed_commission` | money, USD |
| `effective_rate_pct` | percent, 2 dp |

Mechanisms: versions of one transaction, statuses and amounts changing (B); void rows that keep their amount (Awin
declined, Partnerize rejected, some digidip denied) (B); cuts in place (Impact, Pepperjam, FlexOffers, digidip) (B);
separate negative entries (CJ corrections, Rakuten cancellation lines, AvantLink adjustments dated when entered) (B);
lines or entries counted as orders (B); month cut on the network's own dates (Impact Pacific with offset, AvantLink
Mountain, FlexOffers and Pepperjam by program) (B); mixed currencies (B); Partnerize item rejections (B); listed rate
against effective rate (B); digidip's 12-hour ISO strings (B, digidip's format); digidip whole-hour offsets (B);
Rakuten feed choice, with no commission changes but cancellations (A); Rakuten event copies collapsed per pull (A);
CJ correction flag not pulled (A); AvantLink inactive programs frozen (A); FlexOffers alternating versions (B, with the
kept version per pull A). Naive solver: sum the latest row's commission per row, trusting statuses and amounts, with
no conversion.

### 5.2 F2 Accrual at close against now (controller)

> At the October close we booked commission for our [network] program with [Advertiser A] from the last report data
> we had pulled before [close] UTC on 1 November 2026, the end of 31 October in [zone]. This export runs to 12:00 UTC
> on 1 December 2026. Take orders placed in October 2026, taking each order's date exactly as the network's report
> writes it, with orders and commission counted as in our October close: [D8] [network sentence] Give me: the net
> commission in that last pull before the close (what we accrued), with each transaction as it stood in its latest
> version pulled before the close; the net commission now; and the change between them in three signed parts, so
> that the accrual plus the three parts equals the net now. Late reports: the commission now on every order, and on
> every correction, that first appeared in our pulls after the close. Reversals: minus the commission we had accrued
> on the original entries of accrued orders whose original entries the network has since reversed or declined in
> full, meaning every one of them now counts as zero under these rules or shows zero commission. Amendments: every
> other change in commission on orders we had accrued. Also tell me how many October orders first appeared in our
> pulls after the close; a correction is not an order. Amounts in US dollars to the cent: convert each amount at full
> precision at the rate in the rates file for the order's date as the report writes it, and round only the final
> figures.

Parameters: [close] and [zone] from section 4 (Impact 07:00, US Pacific time; AvantLink 06:00, US Mountain time;
Pepperjam and FlexOffers 04:00, US Eastern time; CJ, Rakuten, Awin and Partnerize 00:00, UTC). digidip is not in F2.

| Field | Type |
|---|---|
| `accrued_at_close` | money, USD |
| `net_now` | money, USD |
| `change_late_reports` | money, USD, signed |
| `change_reversals` | money, USD, signed |
| `change_other_amendments` | money, USD, signed |
| `late_orders` | int |

Mechanisms: reconstructing the close from pull versions (A: what was pulled before the close depends on Mate's pull
schedule); entries first reported after the close (B); pending at close, reversed now (B); amendments after the close
(B); the close in the network's own zone (B). Naive solver: today's statuses and amounts for the accrual.

### 5.3 F3 Click-throughs and activations to credited orders (Mate growth lead)

> How did our traffic to [Advertiser A] through [network] convert in October 2026? Use UTC for both clicks and
> orders. Tell me: how many click-throughs our redirect sent to the store through [network]'s tracking in October
> (every click-through we recorded counts); how many times our app or browser extension switched on cashback at the
> store in October; how many October orders the network credited to those October click-throughs (an order is credited
> to a click-through when one of its entries carries that click-through's reference; count each order once); the
> conversion rate (credited orders per click-through); the median minutes from click-through to order across those
> orders, from the click-through whose reference the order's entries carry (the earliest such click-through if there
> are several) to the order time on the order's earliest entry; and the net commission on those orders as things stand
> at 12:00 UTC on 1 December 2026. Orders and commission are counted as in our monthly close: [D8] [network sentence]
> Amounts in US dollars to the cent: convert each amount at full precision at the rate in the rates file for the
> order's date in UTC, and round only the final figures.

The pack's `program.csv` and README give the zone of the network's order times (section 4, F3 zone). digidip is not
in F3.

| Field | Type |
|---|---|
| `click_throughs` | int |
| `activations` | int |
| `credited_orders` | int |
| `conversion_rate_pct` | percent, 2 dp |
| `median_minutes_to_order` | number, 1 dp, tol 0.05 |
| `commission_on_credited` | money, USD |

Mechanisms: the click reference is the only exact join (B: networks echo our sub-id); references with no click event
(A); CJ entries with no reference (B); Rakuten drops the reference for clicks over 30 days old (B); other networks'
clicks to the same store (B); activations are not click-throughs (B); repeat activations within a day (A: Mate's app
logs each switch-on); several transactions on one click and several lines per order (B); unconverted network zones
(B); orders long after the click (B); bot-like click origins counted by rule (B). Naive solver: join by merchant and
time, count transactions, no zone conversion.

### 5.4 F5 Brand cashback decisions and balance owed (Mate finance lead)

> I need October's shopper-cashback numbers for [Brand A] for the month-end close, in UTC. Count each award once, in
> the month of its first decision. Tell me: how many cashback awards at this store we decided in October, confirmed
> or turned down; how many we confirmed and the total of the amounts recorded when we confirmed them; how many we
> turned down, by the reason recorded, using each reason exactly as written; the confirmed cashback credited to
> shoppers' Checkmate accounts during October, whenever it was confirmed; and the confirmed cashback for this store
> that had not been credited by the end of October, counting every award confirmed since the program began. US dollars
> to the cent.

| Field | Type |
|---|---|
| `decided` | int |
| `confirmed` | int |
| `confirmed_amount` | money, USD |
| `turned_down_by_reason` | map, reason exactly as written to int |
| `credited_in_october` | money, USD |
| `confirmed_not_credited_at_month_end` | money, USD |

README facts (vendor_semantics/mate_code.md section 2): a decision is made once and never redone; awards do not
expire and are not reversed after a decision; credits are wallet credits of the decided amount, made at the decision
when the award is already linked to an account; the reason "order_status:EXPIRED" is the store platform's expired payment
authorization, not a cashback expiry; a reason "order_not_found_after_days:<N>" carries the order's age in whole days
at that run; the events are Mate's analytics events as exported through Customer.io, and events triggered by requests
Cloudflare scores as automated can be missing.

Mechanisms: offers are not awards (B: Mate's product makes an offer on each discount-page visit); no "created" event
for onboarding awards (A); duplicate decision rows (A); reasons as written, 60 and 61 days apart (B); credits at the
moment of decision (B); the balance needs every decision and credit since March (B); decisions about 31 days after the
order (B). Naive solver: count from created events and sum estimated amounts.

### 5.5 F6 Cashback margin on network purchases (Mate finance lead)

> For cashback awards Mate created in [month] 2026 (UTC) on purchases tracked through [network], I want our margin as
> things stand at 12:00 UTC on 1 December 2026. Count each award once, and each network order once: an award's purchase
> is the order in the network's report whose entries carry the click reference recorded on the award, and an award
> whose click reference appears on no entry brings no commission. Network orders and commission are counted as in our
> monthly close: [D8] [network sentence] Tell me: how many awards there were; the net commission the network reports
> now on their purchases; the cashback we promised, meaning the amounts recorded on the awards when they were created;
> the cashback we have confirmed, at the amounts recorded when we confirmed it; how many awards we turned down; and our
> margin: net commission, minus confirmed cashback, minus the promised amount of awards not yet decided. US dollars to
> the cent; convert other currencies at full precision at the rate for the order's date in UTC, rounding only the
> final figures.

| Field | Type |
|---|---|
| `awards` | int |
| `net_commission` | money, USD |
| `cashback_promised` | money, USD |
| `cashback_confirmed` | money, USD |
| `awards_turned_down` | int |
| `margin` | money, USD |

Mechanisms: linking awards to purchases by click reference (B); several transactions on one click (B); the promise is
not commission times rate (B: boosts and payout rates, re-resolved at decision); network reversals become turned-down
awards (B); decisions about 68 days after purchase, so many awards are undecided at the export (B); commission
currency (B); F1's network mechanisms (B and A as there). Naive solver: commission times payout rate as the promise,
all awards treated as decided.

### 5.6 EG1 Brand holdout readout (brand CRM lead)

> Mate ran a holdout test on the emails it sends our shoppers. Between [start date] and [end date] ([store time zone]),
> each shopper Mate was about to email was put at random either in the emailed group or in a held-out group of about
> [N]% who were not sent that email. I'd like the readout for shoppers first put in a group between those dates; a
> shopper first put in a group before [start date] is not part of it. Count each shopper once, as one person per email
> address (the address each group record names; a record that names no address counts as its own shopper), in the
> group they were first put in, and leave out shoppers put in both groups between those dates. Compare the groups as
> they were assigned, whatever was actually sent afterwards. An order is a shopper's if it was placed under their
> email address. Leave out test orders and orders we cancelled everywhere, including when deciding who bought. For
> each group, give the number of shoppers, the number who placed at least one order in the 7 x 24 hours after they
> were first put in a group, and our net sales from all their orders in those hours: each order's subtotal as things
> stand in this export, meaning the price of its items after discounts and after any items refunded, removed or
> returned, before tax and shipping; money refunded without an item is not taken off. Then give the extra net sales
> the emails brought in: the emailed group's net sales minus the number of emailed shoppers times the held-out group's
> net sales per shopper. Amounts in [currency] to the cent, rounding only the final figures.

Parameters: [start date] and [end date] from the unit (`eligible/EG1.csv`); [N] is the held-out share the test record
shows at the export (100 minus its send percentage), or, if the record cannot be read, the nearest of 5, 10 and 20 to
the observed held-out share of first assignments; [currency] is the store's.

| Field | Type |
|---|---|
| `emailed_shoppers` | int |
| `held_out_shoppers` | int |
| `emailed_buyers` | int |
| `held_out_buyers` | int |
| `emailed_net_sales` | money |
| `held_out_net_sales` | money |
| `incremental_net_sales` | money, signed |

Units: one per brand, the unit picked by the seed (section 8). Windows that would contain a change to how Mate logs
or assigns holdout groups (12 and 18 June, 1 July, 11 September, 28 October 2026) are not eligible as calendar
months, and whole tests that span one end on the second day before it: one partner brand (17 to 26 October) and
a second partner brand (7 to 26 October), which keep 1,935 and 1,256 shoppers with 222 and 119 held out
(`prereg_sql/p05_eg1_short_windows.csv`). If the test record shows an edit inside the unit's window, the task is
dropped under section 9.6.

Mechanisms: repeat assignment records (A: each trigger logs again); shoppers in both groups (B: bounce, conditional
and conquest tests draw on the device but are read by email); held-out shoppers mailed by other campaigns (B); emailed
shoppers never mailed (B: suppression after assignment); buyers mid-checkout at assignment (B); cancelled and refunded
orders (B); the order feed's Mate-attribution flag, which is not incrementality (B); prefixed group labels (A). Naive
solver: Mate's own readout recipe (first exposure per raw id, first order, as-placed value, cancelled orders kept).

### 5.7 M2 Split-test readout (Mate growth lead)

> In campaign [id] we split recipients between [N] versions of an email from [start date] to [end date], US Eastern
> time[, which moves from EDT to EST on 1 November 2026]. The versions are the email actions under parent action
> [parent id] with at least 1,000 sends between those dates, the period in which all of them were sending: [version A
> is action <id> and version B is action <id>]. As things stand in this export, for each version and for its emails
> sent between those dates, give me the emails delivered, the emails opened, the emails clicked, and the click rate
> (emails clicked per email delivered); then tell me which version won on that click rate, and if two versions tie,
> name the one listed first. [D9] Count each email once, however many times it was recorded. [D11]

Parameters from `eligible/M2.csv`: campaign, parent action, the window, and the version list (versions A, B, ... in
ascending action id order). Version and window rule, applied before the hash (`prereg_sql/p04b_m2_split_days.csv`):
among the split's email actions, the versions are the set of two or more whose common sending period (from the latest
first send day to the earliest last send day, US Eastern) is not empty, in which each has at least 1,000 sends and no
other action of the split has 1,000 or more; where several sets qualify, the one with the most sends in its window.
The bracketed EDT/EST clause appears only when the window runs past 31 October.

| Field | Type |
|---|---|
| `delivered` | map, version label to int |
| `opened` | map, version label to int |
| `clicked` | map, version label to int |
| `click_rate_pct` | map, version label to percent, 2 dp |
| `winner` | string, a version label |

Mechanisms: machine opens differ between versions (B); machine clicks (B); uneven splits (B); sequential versions
under one parent, closed by the version rule (B); repeated event rows (B); late engagement (B). Naive solver: any open
and any click count.

### 5.8 K1 The flow platform flows, month-end (brand CRM lead or founder)

> I'm putting October's email and SMS numbers into our board pack and need the automated-flow side from the flow platform. For
> the flow messages we sent in October 2026, with the month's days as the flow platform dates them and the figures as they stand
> in this export, tell me: how many flow emails the flow platform counted as delivered; how many orders and how much revenue
> the flow platform credits to those emails (whenever the order came in); how many flow texts the flow platform counted as delivered; how
> many orders and how much revenue the flow platform credits to those texts; and flow email revenue per 1,000 delivered emails
> for the month as a whole. Count every flow that sent anything in the month, whatever its status is today; a flow sent
> something if the flow platform counted at least one recipient for it in the month, on any channel. Push notifications and any
> other channel are not part of this. Orders are the orders the flow platform credits, not buyers, and revenue is the order value
> the flow platform credits, before any refund, in US dollars to the cent.

| Field | Type |
|---|---|
| `email_delivered` | int |
| `email_orders` | int |
| `email_revenue` | money, USD |
| `sms_delivered` | int |
| `sms_orders` | int |
| `sms_revenue` | money, USD |
| `email_revenue_per_1000_delivered` | money, USD |

Mechanisms: the flow list misses flows that still send (A: Mate's code does not page the lookup); status today is not
October's status (B); precomputed daily rates (B); channels mixed in one table (B); credited buyers next to credited
orders (B); send-day crediting (B); all-zero rows (B). Naive solver: flows in the flow list that are live today, rates
averaged by day.

### 5.9 K2 Top flows (brand CRM lead)

> Which of our the flow platform flows earned the most from what we sent in October 2026? Rank flows by the revenue the flow platform
> credits to their October sends, taking each flow as a whole (all of its messages, on every channel) and counting
> every flow that sent anything in the month, whatever its status is today; a flow sent something if the flow platform counted at
> least one recipient for it in the month, on any channel. For the top three, give each flow's id as it appears in
> this export, its credited revenue and its credited orders, highest revenue first; if two flows tie on revenue, list
> them in the alphabetical order of their ids. Then tell me how many flows sent anything at all in the month, and what
> share of all flows' credited revenue the top three brought in together. Use the figures as they stand in this
> export, with the month's days as the flow platform dates them; orders are the orders the flow platform credits, and revenue is the order
> value the flow platform credits, before any refund, in US dollars to the cent.

| Field | Type |
|---|---|
| `top_flow_ids` | list of 3 strings, ordered |
| `top_flow_revenue` | list of 3 money values, USD, ordered |
| `top_flow_orders` | list of 3 ints, ordered |
| `flows_that_sent` | int |
| `top_share_pct` | percent, 2 dp |

Mechanisms: unlisted flows in the true top three (A); ranking only live flows (B); single messages instead of flows
(B); email revenue only (B); multichannel flows (B); flows sharing a name (B). Naive solver: top three of the listed,
live flows by email revenue.

### 5.10 K3 Flows started by Mate's shopper signals (Mate account manager)

> Some of our the flow platform flows start when Mate (which used to be called Checkmate) tells the flow platform that a shopper viewed a
> product, added to cart, started or finished checkout, or browsed a page. For the messages we sent in October 2026,
> with the month's days as the flow platform dates them and the figures as they stand in this export: how many of those flows
> sent anything, how many messages the flow platform counted as sent to recipients (its recipients count, which includes bounced
> and failed sends), and the orders and revenue the flow platform credits to them, counting every channel. What share of the
> revenue the flow platform credits to all of our flows for the month, on every channel, is that? Count a flow if our flow list
> shows it starting from one of Mate's events, whatever its status is today; flows started by our other tracking
> tools, by the flow platform's own site tracking, or by a list or a segment don't count. A flow sent something if the flow platform
> counted at least one recipient for it in the month. Orders are the orders the flow platform credits, and revenue is the order
> value the flow platform credits, before any refund, in US dollars to the cent.

| Field | Type |
|---|---|
| `mate_flows_sending` | int |
| `mate_flow_messages_sent` | int |
| `mate_flow_orders` | int |
| `mate_flow_revenue` | money, USD |
| `mate_flow_revenue_share_pct` | percent, 2 dp |

Mechanisms: event names say "[Checkmate]", not Mate (B); lookalike flows from other pixels (B); the flow platform-native browse,
cart and checkout flows (B); Mate flows not live today (B); the share's denominator includes unlisted flows (A);
list- and segment-triggered flows (B). Naive solver: live Mate flows only, denominator from listed flows.

### 5.11 M1 Lifecycle campaign, month-end (Mate CRM lead)

> For our Customer.io campaign [id], take every email it sent in [month] 2026, US Eastern time, using the time this
> export gives each email's sent event. As things stand in this export, how many of those emails were sent, how many
> were delivered, how many were opened, how many had a link clicked, how many people unsubscribed after receiving one,
> how many people marked one as spam, and how many of the emails bounced? [D9] Count each email and each person once,
> however many times it was recorded; a person is one recipient address. [D11]

| Field | Type |
|---|---|
| `emails_sent` | int |
| `emails_delivered` | int |
| `emails_opened` | int |
| `emails_clicked` | int |
| `people_unsubscribed` | int |
| `people_marked_spam` | int |
| `emails_bounced` | int |

Units: one per campaign, the month picked by the seed; campaigns drawn for M2 are not used. Mechanisms: machine opens
(B); synthetic opens at click time (B); machine clicks (B); duplicate unsubscribe events (A: cause not established,
counted as a collection artifact); drafts never sent (B); month cut in US Eastern time (B); engagement after the month
(B); bounces (B). Naive solver: any open and any click, event rows instead of emails.

### 5.12 M3 Mate's targeting emails for a brand (Mate account manager)

> Mate emails shoppers who browsed or left checkout at [the brand] with an offer on the brand's behalf. For October
> 2026, US Eastern time, counting each thing in the month it happened (by the time this export gives it) and as things
> stand in this export: how many of these emails Mate sent for the brand, how many different shoppers they went to, how
> many different shoppers clicked through from one of them, how many different shoppers unsubscribed from them, how
> many different shoppers marked one as spam, and how many different addresses bounced. Count every email Mate sent for
> the brand, whichever system sent it, and each email once. A click counts unless the sending system flagged it as made
> by a machine. A shopper is one email address.

| Field | Type |
|---|---|
| `emails_sent` | int |
| `shoppers_emailed` | int |
| `shoppers_clicked` | int |
| `shoppers_unsubscribed` | int |
| `shoppers_marked_spam` | int |
| `addresses_bounced` | int |

Mechanisms: a second sending system (B); Customer.io nudges logged again in the SparkPost send log (A); repeated
event rows per person (B); message ids missing on discount emails' events (A); machine clicks flagged only by
Customer.io (B); events in October on September sends (B); month cut in US Eastern time (B). Naive solver: SparkPost
rows only, rows instead of people.

### 5.13 IF4 New-customer offer used again (CRM lead)

> Our new-customer offer uses discount codes that start with [PREFIX] (in any mix of capital and small letters), and
> it is meant for a customer's first order. For orders placed in October ([store time zone] time) that used one of
> those codes, leaving out test orders and orders we cancelled: how many came from customers who had ordered from us
> before; how many of those had no earlier order under the same email address; how much those codes themselves took
> off the repeat customers' orders; and how many different people placed those repeat orders? Someone has ordered
> before if an earlier order in this export, other than a test order or an order we cancelled, came from the same
> customer account or the same email address, or was shipped to the same address (street, apartment or unit, and
> postcode). Orders joined this way, directly or through a chain of such links, belong to one person. Use the date each
> order was placed. Amounts in [currency] to the cent.

| Field | Type |
|---|---|
| `repeat_orders` | int |
| `repeat_orders_new_email` | int |
| `code_discount_on_repeat_orders` | money |
| `repeat_people` | int |

Parameter rule (section 6.4): [PREFIX] is the store's offer family from `eligible/IF4.csv`, rewritten with the pack's
brand replacements. At build the reviewer lists every distinct code starting with [PREFIX] on October orders, with its
order count and discount title. If a code used on 5 or more October orders is plainly another offer (a returning-
customer, occasion, partner or event offer), [PREFIX] is lengthened to the shortest literal prefix that excludes every
such code and keeps the family's other codes; if none exists, or fewer than 50 October offer orders remain, the task is
dropped under section 9.6.

Mechanisms: the order's customer-order count is today's value (B); repeat customers under a new email, found through
a shared account or shipping address (B); single-use pop-up codes (B); imported history (B); test and cancelled orders
(B). Naive solver: customer-order count above one, one code string, email match only.

### 5.14 IF5 Fraud review (finance lead)

> For orders placed in October ([store time zone] time) that we have cancelled as fraud, whenever we cancelled them,
> leaving out test orders: how many were there; their order totals as placed; how much money we had actually collected
> on them and later refunded; how much money we collected on them that we still hold now; how many had a fulfillment
> recorded before we cancelled them; and how many different people placed them? Money is collected only when a charge
> went through; a card hold that was never captured is not money collected. Orders belong to one person if they share
> an email address, a customer account or a shipping address (street, apartment or unit, and postcode), directly or
> through a chain of such links among these orders. Amounts in [currency] to the cent.

| Field | Type |
|---|---|
| `fraud_orders` | int |
| `fraud_order_value` | money |
| `collected_then_refunded` | money |
| `collected_still_held` | money |
| `fulfilled_before_cancel` | int |
| `fraud_people` | int |

Mechanisms: voided authorizations (B); captured and refunded (B); still paid (B); fulfilled before cancellation (B);
"declined" is a different reason (B); repeat attempts (B). Naive solver: order value as money lost, refunds without
captures, one person per order.

### 5.15 IF6 Mate codes used by someone else (Mate cashback programme lead)

> Mate sends our shoppers personal cashback codes; each code is meant for the shopper it was sent to. For orders
> placed in October ([store time zone] time) that used one of those codes (whatever its capitalisation), leaving out
> test orders and orders we cancelled: how many were placed by the shopper the code was sent to under the same email
> address; how many by that shopper under another address, meaning both addresses were seen at our store on one and
> the same device or browser at any time in this export (no chains), or are the same Gmail mailbox written with dots or
> a plus tag; how many by someone else; and the cashback confirmed by now on the codes someone else used, with awards
> not yet decided or turned down counting as zero. Amounts in [currency] to the cent.

| Field | Type |
|---|---|
| `by_recipient_same_email` | int |
| `by_recipient_other_address` | int |
| `by_someone_else` | int |
| `cashback_on_someone_else` | money |

Mechanisms: the buyer's email differs from the recipient's (B); most of those share a device (B: the same shopper
under another address); Gmail aliases (B); codes in mixed case (B); cashback undecided at the export (B). Naive
solver: every mismatched email counted as sharing.

### 5.16 J1 Site search report (e-commerce lead)

> I'm reviewing how shoppers use the search box on our store in October 2026. Please work from visits that began in
> October, [store time zone], and leave out visits our analytics marks as automated traffic, except that a visit in
> which an order was placed always counts (orders from our order export, leaving out test orders and orders we
> cancelled). I'd like the number of searches shoppers made, the number of visits that included at least one search,
> how many of those searches found no products, and the five search terms used in the most visits, with the number of
> visits for each. A search is one term in one visit: running the same term again in the same visit (paging through
> results, re-sorting, coming back to it) is still one search. Terms that differ only in capital letters or spacing
> are the same term, and a plus sign or %20 between words counts as a space; write terms in lower case with single
> spaces. Leave out blank searches: a search with no term, or only spaces. A search found no products only if the
> shopper was shown no products for that term at any point in the visit. If terms tie for fifth place, take them in
> alphabetical order.

| Field | Type |
|---|---|
| `searches` | int |
| `search_visits` | int |
| `no_result_searches` | int |
| `top_terms` | map, 5 terms (lower case, single spaces, or the pack's token) to int |

Mechanisms: the same term recorded again in a visit (B); exact duplicate events and double-fires within 2 seconds (A);
bot-flagged traffic (B); blank terms from search apps (B); capital and spacing variants (B); no-result pages (B); the
month cut in the store's zone (B). Naive solver: events instead of visit-terms, bots kept, spellings counted apart.

### 5.17 J2 Search and sales (growth lead)

> Does on-site search help us sell? Take every shopper visit that began in October 2026, [store time zone], and split
> them into two groups: visits where the shopper searched before placing any order in that visit, and all other
> visits. A visit counts as searched if a search with a term happened before the visit's first order (by the creation
> time our order export gives the order), or at any time if the visit placed no order. For each group give the number
> of visits, how many of those visits placed at least one order, and the product sales of the orders placed in them.
> [D2] Use the orders in our order export, leaving out test orders and orders we cancelled; each order belongs to the
> visit recorded on it, and orders with no recorded visit are not part of this. [D4] [D5, currency = the store's]

| Field | Type |
|---|---|
| `searched_visits` | int |
| `searched_visits_with_order` | int |
| `searched_visit_sales` | money |
| `other_visits` | int |
| `other_visits_with_order` | int |
| `other_visit_sales` | money |

Mechanisms: bot-flagged visits (B); real orders in bot-flagged visits (B); searches only after the purchase (B);
purchase events missing for orders (A); the visit table's purchase counter inflated (A); a second order in a visit
(B); test orders (B); month cut (B). Naive solver: the visit table's counters.

### 5.18 J3 Checkout drop-off (CRM lead)

> I'm sizing our abandoned-checkout emails for October 2026. Take the shopper visits that began in October, [store
> time zone], in which our analytics recorded the shopper starting checkout. Give the number of those visits; how many
> ended in an order, meaning an order placed in that visit or on the same device (as our analytics identifies it)
> within 24 hours after the visit's last checkout start; how many were abandoned (no such order); and the total value
> of the abandoned carts, taking each abandoned visit's cart total at its last checkout start, converted to [currency]
> at the rate in the rates file for the date of that checkout start in [store time zone]. A checkout start with no cart
> total adds nothing to the value; convert each cart at full precision and round only the total. [D2] Use the orders
> in our order export, leaving out test orders and orders we cancelled; an order belongs to the visit recorded on it.

| Field | Type |
|---|---|
| `checkout_visits` | int |
| `converted_visits` | int |
| `abandoned_visits` | int |
| `abandoned_cart_value` | money |

Mechanisms: several checkout starts per visit (B); the cart reference changes at purchase (B); orders with no checkout
start (B: express and wallet checkouts); orders in a later visit on the same device (B); purchase events missing (A);
bot-flagged checkout visits (B); carts in the shopper's currency (B); device ids missing (A). Naive solver: start
events, cart-token join.

### 5.19 J4 Email and SMS sales (CRM lead)

> How much did our [platforms] messages sell in October 2026? Count orders placed in October, [store time zone], from
> our order export, leaving out test orders and orders we cancelled. An order is credited to these messages if the
> visit recorded on the order came from a link in them, or, when that visit came from no campaign-tagged link at all,
> if the most recent campaign-tagged visit on the same device (as our analytics identifies it) in the 7 x 24 hours
> before the order was placed came from one. For this look-back any campaign-tagged visit counts, whether or not our
> analytics marked it as automated. Each order counts once. A visit came from these messages if its campaign source
> contains one of these platform names, ignoring capital letters and spaces. Give the number of credited orders; how
> many of them were placed in the tagged visit itself; their product sales; and the number of shopper visits that
> began in October and came from these messages. [D2] [D4] [D5, currency = the store's]

Parameter rule: [platforms] is the list of names from the fixed vendor list (the flow platform, Attentive, Postscript, Braze,
Iterable, Listrak, Omnisend, Mailchimp, Dotdigital, Bluecore, Cordial, Sailthru, Emarsys) that appear in the store's
October campaign sources on 20 or more visits, written as an "and" list.

| Field | Type |
|---|---|
| `credited_orders` | int |
| `same_visit_orders` | int |
| `credited_sales` | money |
| `message_visits` | int |

Mechanisms: source labels written several ways (B); the 7-day device window (B); a later tagged visit from another
channel takes the credit (B); bot-flagged message visits, link scanners among them (B); visits without a device id
(A); the window crossing the month start (B); orders with no visit (B). Naive solver: same-visit tags, exact
lower-case labels.

### 5.20 J6 Organic search page report (Mate SEO lead)

> How did our coupon page [page] do in Google web search in October 2026? Use Search Console's own dates (Pacific
> time) and web results only: rows with search type WEB in this export, not image, video or news results. The page is
> the single URL exactly as Search Console reports it in this export. Give total clicks; total impressions;
> click-through rate; average position, weighted by impressions, where 1 is the top result; the clicks from searches
> whose query Google does not report; and how many different reported queries brought at least one click.

| Field | Type |
|---|---|
| `clicks` | int |
| `impressions` | int |
| `ctr_pct` | percent, 2 dp |
| `avg_position` | number, 2 dp, tol 0.01 |
| `unreported_query_clicks` | int |
| `clicked_queries` | int |

Checks done before the hash (`prereg_sql/p03_j6_pages.csv`, `p03b_gsc_exportlog.csv`): no web row on an eligible page
has a blank query without the withheld flag, so no further rule is needed; the export log shows no correction for an
October day. Mechanisms: queries withheld by Google (B); zero-based position in the export (B); non-web search types
(B); ties among queries (B). Naive solver: totals from rows with a query, position without the +1.

## 6. Eligibility

All lists were built from records before any draw (`build_eligible.py`, `eligible/SUMMARY.csv` gives every step and
the units left after it). They hold business ids only.

### 6.1 Store rules (every store, brand or Mate merchant)

- **S1 connected:** in `stores.csv`.
- **S2 active:** last order on or after 20 November 2026 (not applied to K1 to K3 and M3, as their designs did not).
- **S3 trading store:** not a staging shop (Amendment 2: more than half of 90-day orders are test orders).
- **S4 prior use:** not in `eligible/ledger_prior.csv` (section 8.1).
- **S5 store time zone (EG1, IF4 to IF6, J1 to J4):** the the store platform time zone is recorded in the merchant details
  mirror and agrees with the store's order hours: counting its non-test online-store orders placed in October 2026 by
  hour of day in that zone, the six consecutive hours with the fewest orders (wrapping past midnight) start at any hour
  from 18:00 to 05:00, and there are at least 100 such orders. A store that fails is not eligible
  (`prereg_sql/p01b_store_tz_web_hours.csv`). Among stores with at least 100 such orders, the rule passes every store
  set to an American zone and fails every store set to an Asian zone, the one set to Etc/UTC, and the European-zone
  stores whose orders follow American hours.

### 6.2 Family rules and counts

| Family | Rule (from records) | Before the prior-use and store rules | Eligible |
|---|---|---|---|
| F1 | network program with at least 30 transactions in October 2026 (by the order date as written) and non-zero commission on some pull (design); no mapped Mate merchant in the prior ledger or a staging shop | 357 | 268 |
| F2 | F1's rules without digidip | 304 | 218 |
| F3 | F1, not digidip, at least one October click-through (design); exactly one mapped Mate merchant, which has no other program on the network in Mate's network-program directory; FlexOffers and Pepperjam programs with a zone under rule F3-Z | 290 | 205 |
| F5 | the store-platform rail brand with 50 to 8,000 award decisions in October 2026 (UTC) | 149 | 83 |
| F6 | network x award month, Jul to Oct 2026, with at least 100 network-tracked awards created (UTC) | 25 | 25 (7 networks) |
| EG1 | the critique's 8 brands' units after the change-date rule (section 5.6) | 10 | 10 (8 brands) |
| M2 | finished splits whose versions and window follow section 5.7's rule | 9 | 9 |
| IF4 | offer family (section 6.4) on at least 50 non-test, non-cancelled October orders (UTC); at most 8,000 October orders; no reused other offer under the prefix | 124 | 53 |
| IF5 | at least 10 October orders cancelled as fraud; at most 20,000 October orders | 73 | 38 |
| IF6 | the identity design's base (pixel live on 28 of 31 October days, device ids on at least half of page views, at least 300 October orders); at least 50 October orders with a Mate cashback code; at most 400,000 October visits | 34 | 30 |
| J1, J2 | journeys design rules 1 to 5 and 7; at least 200 visits with a search | 75 | 72 |
| J3 | the same; at least 200 shopper visits that started checkout | 116 | 111 |
| J4 | the same; at least 200 visits tagged by the store's email or SMS platforms | 87 | 86 |
| J6 | /merchants/ page with at least 1,000 web impressions and 20 web clicks in October (Pacific dates) | 163 | 163 |
| K1, K2 | the flow platform flow rows refreshed on or after 29 November; at least 10,000 flow email recipients; credited revenue above zero; pack at most 40 MB; store currency USD (K2 also needs at least 3 flows with credited revenue, met by all) | 310 | 158 |
| K3 | K1's rules and a listed flow started by a "[Checkmate]" event that sent in October | 47 | 24 |
| M1 | campaign x US Eastern month (Aug to Oct 2026) with 1,000 to 100,000 sends and every sent row with a recipient and a subject | 51 | 51 (29 campaigns) |
| M3 | 2,000 to 100,000 Mate targeting emails in October 2026 across both sending systems | 357 | 187 |

### 6.3 Sources of the lists

`cashback_affiliate/units_program_month_eligible.csv`, `out/q42_merchants.csv`, `out/q47`, `out/q49`;
`experiments_growth/out/q11_summary_by_test.csv` and `eligible_units.csv`; `identity_fraud/sql/q20`, `q30`,
`eligible_base_oct2026.csv`; `journeys_search/eligible_units.csv`, `eligibility_inputs.csv`;
`marketing_email/out/k06`, `k09`, `k10`, `n07`; and the pre-registration queries in `prereg_sql/` (p00 to p07, 13.8 GB
billed in all, `prereg_cost_log.csv`).

### 6.4 IF4 offer family (parameter rule)

A family is the leading letters of an upper-cased code (up to its first character that is not a letter). Listed
families start with WELCOME, WLCM, FIRST, NEWCUST, NEWBIE, NEWSUB, NEWSLETTER, HELLO, JOIN, SIGNUP, SUBSCRIBE, SMS,
TEXT, EMAIL, INTRO or POPUP and are used on at least 5 non-test, non-cancelled October orders; families starting with
WELCOMEBACK are returning-customer offers and never qualify. The store's offer family is its root family (no shorter
listed family is a prefix of it) with the most October orders using any code that starts with it. A store is not
eligible when a longer family starting with its offer family is used on 5 or more October orders through at most half
as many distinct codes (a reused code of another offer). Source: `prereg_sql/p02_if4_code_families.csv`.

## 7. Packs and de-identification

### 7.1 Rules for every pack

- One salt per task, 32 random bytes, held only in the build process. Ids become HMAC-SHA256 pseudonyms (16 hex
  characters) per id class (shopper, account, device, browser, order, customer, address, click reference, award,
  delivery, cart, checkout, visit), so joins survive inside a task and never across tasks.
- Never in a pack: names, emails, phones, street addresses, IP addresses or hashes of them, user agents, latitude and
  longitude, cities, postal codes, raw device ids, cookies, storage dumps, full URLs with query strings, free-text
  notes. Locations stop at country and state or province.
- Brand and store names, domains, network program ids, Mate merchant ids and campaign names are replaced by neutral
  labels (Advertiser A, Brand A, Program P1), consistently everywhere they occur: product titles, discount codes, page
  paths, campaign tags, subjects, flow names, search terms and query text. Third-party tool and network names stay.
- Creator, staff and person names in codes, tags, subjects and flow names are replaced by consistent labels.
- `pii_scan` (BUILD_STANDARD) and an extended scan (emails, IPv4 and IPv6, digit runs of 7 or more, URL query
  strings, UUIDs, 20-character device ids) return nothing. Every replacement is recorded in `key/meta.json`.
- Amounts, dates, quantities and record structure are never changed. Each pack is pulled at one snapshot time and
  frozen with its key: the pack is the truth.
- Each README describes every file truthfully, in the source's own terms, and never as a trap. Example:
  `flows.csv` is "the flow list as our integration synced it, with each flow's status today".

### 7.2 Packs by family

| Families | Files | Scope and family-specific rules |
|---|---|---|
| F1, F2 (F3 adds three files) | `report_history.csv` (the network's columns minus excluded ones; one row per distinct state of a transaction with `first_pulled_at_utc` and `last_pulled_at_utc`; identical consecutive pulls collapsed), `report_items.csv` (Partnerize items), `program.csv` (labels, listed rate, the reporting zone, F3's order-time zone), `fx_rates.csv` (1 Aug to 1 Dec 2026), `README.md` (section 4 notes, the network's own column and status definitions) | every transaction of the program with an order date (as written) from 1 Aug to 30 Nov 2026 and every version pulled to the export moment; AvantLink by the order numbers of in-scope sales; digidip with `date_timestamp` and `click_date_timestamp`; CJ `shopperId`, Impact `SubId1`, Rakuten `u1` and the other networks' click-reference fields in the click-reference class; other free-text sub-ids dropped; product names to labels and SKUs hashed; voucher codes naming the brand replaced |
| F3 | plus `clicks.csv` (click id, time UTC, device, signed-in flag, source, surface, origin, redirect kind, network, bot score, verified-bot flag), `activations.csv`, `click_references.csv` | 1 Aug to 30 Nov 2026 UTC, every network and plain redirect for the store |
| F5 | `cashback_events.csv` (offer, code use, decision, account link, credit: time UTC, award, shopper and account pseudonyms, award type, origin, platform, amounts, statuses and reasons, decided and estimated amounts, embedded times), `program.csv`, `README.md` | decisions, links and credits from 1 Mar 2026 to the export; offers and code uses from 1 Aug 2026; shopper-specific codes, checkout and cart tokens, claim URLs and first names dropped |
| F6 | `cashback_events.csv` (as F5, network-tracked awards whose click went through the network, created from the month before to the month after, with all later events), `report_history.csv` (every transaction of the network carrying a Mate click reference created in that window, with corrections against those orders), `fx_rates.csv`, `README.md` | per-task advertiser labels; if over 40 MB, the window becomes the month plus or minus 7 days, decided from row counts before building and logged |
| EG1 | `assignments.csv` (record id, time UTC, test name with the brand replaced, group label as logged, shopper key from the email the record names, else from its account id), `emails_sent.csv`, `orders.csv` (current-state scalar columns, email and customer keys, the order feed's Mate-attribution flag), `refunds.csv`, `README.md` | assignments from the test's first record to the unit's end; every Mate targeting email for the store in the window; every store order from the window's start to its end plus 8 days; no account file; match method and sender addresses dropped |
| M1, M2 | one file per Customer.io event type (sent, delivered, opened, link_clicked, bounced, unsubscribed, marked_as_spam, converted, drafted, attempted, failed, suppressed), `actions.csv`, `README.md` | every delivery of the campaign (M2: of the split) first sent or drafted from the window's start minus 7 days to its end plus 7 days, with all their events to the export moment; flags kept; subjects with handles and partner brands replaced; link hosts and path templates only, query strings removed except utm values; bounce texts masked; README quotes Customer.io's documentation for each flag and says the timestamp is when Customer.io's pipeline sent the event |
| M3 | SparkPost send and event files, Customer.io send and event files, `README.md` | the brand's rows from 24 Sep to 7 Nov 2026 UTC; brand-naming discount codes replaced and shopper-specific codes turned into per-value tokens; match methods dropped |
| K1, K2, K3 | `flow_daily_report.csv` (all channels and all-zero rows, day buckets 1 Sep to 30 Nov 2026), `flows.csv`, `README.md` (the flow platform's definitions from vendor_semantics/messaging.md section 2; send-day crediting in the account's zone, the +00:00 being part of the label, the account's zone not in the pack) | flow and segment names de-identified; ids remapped to neutral ids |
| IF4 | `orders.csv` (orders from 1 Oct 2025 to the export: placed and created times, cancellation, test, source, statuses, discount codes and discount applications with the amount each took off, totals, customer, email and shipping-address keys, ship country and region, today's customer-order count), `README.md` | no identity file; the address key is the salted normalised street line, apartment or unit, and postcode; [PREFIX] rewritten with the pack's code replacements |
| IF5 | `orders.csv` (from 1 Sep 2026), `transactions.csv`, `fulfillments.csv`, `README.md` | no identity file; tracking numbers and links dropped |
| IF6 | `orders.csv` (from 1 Sep 2026), `mate_codes.csv`, `identity.csv`, `README.md` | `identity.csv` holds only device and browser keys seen at the store with the recipient or buyer addresses of the store's code orders, sightings from 1 Sep 2026 to the export, with a source class: order, checkout, checkout contact, checkout event log, store session email (the logged-in customer, the cart's buyer, or the store's Attentive cookie), typed or form email on the site, storage scan, Mate network; no identity-vendor rows (Audience Acuity, third-party sync); the condition C3 sources (typed or form emails, storage scans, and the Attentive-cookie part of store session emails) stay only if C3 is cleared, otherwise they leave the file and store session emails are split by joining to the page-view rows' customer and buyer fields; the store-domain marker is described as "an address at one of the store's own email domains", never as staff |
| J1 to J4 | `visits.csv`, `campaign_tags.csv`, `events.csv`, `orders.csv`, `order_lines.csv`, `fx_rates.csv`, `README.md` | visits that began 22 Sep to 8 Nov 2026 UTC and their events; orders 1 Sep to 30 Nov 2026; search terms used in fewer than 3 visits become per-value tokens after case, spacing and plus-sign normalisation; brand and product names replaced in page paths and every utm value; creator and person names scrubbed from campaign tags; device ids are salted Fingerprint visitor ids |
| J6 | `search_console_page.csv` (every URL-table row for the drawn URL, 1 Sep to 30 Nov 2026, all search types), `README.md` | every store name in queries and URLs replaced by a per-name label (Brand A, Brand B), so two different queries never become one string; README: `sum_position` counts from zero, a withheld query has `query_withheld` true and an empty query, rows are not consolidated, dates are Pacific |

## 8. Draw

### 8.1 The global ledger

One ledger covers the routine split, the earlier mining and question work, and every family here. It starts as
`eligible/ledger_prior.csv` (267 merchant ids): every merchant id that appears as a "merchant_id" value in a JSON file
under `mining/` or `questions/` (Amendment 1), every store the routine split drew or skipped (`DRAW.json`,
`DRAW_EXT.json`, `DRAW_REPL.json`), and the 130 stores in `analysis/base_rates/heldout_merchants.txt`. At draw time
any store the routine split has drawn or skipped since is added and logged. A unit's ledger keys are its store, brand
or Mate merchant (`store:<id>`, for programs every mapped Mate merchant), its program (`program:<network>:<id>`), its
campaign (`campaign:<id>`), its page (`page:<url>`), or for F6 its network within F6. A unit is skipped, and the skip
logged, if any key is already in the ledger; a drawn unit adds its keys. So each store, brand, program, test, campaign
or page is used once across the benchmark, and J4 and K1, EG1 and M3, and K1 to K3 and M3 never share a store.

Two exceptions are disclosed rather than prevented. F6 packs span every advertiser on a network, so an F6 pack can
hold network transactions of a store or program drawn elsewhere; advertisers are labelled per task. J6 pages are Mate's
own pages, a ledger class of their own.

### 8.2 Seeds, order and rules

- Final step before the draw: remove the status line at the top, then write `PREREG_TRACKS.sha256` (sha256sum format)
  listing this file first, then `draw_tracks.py`, `build_eligible.py` and every `eligible/*.csv`. `draw_tracks.py`
  checks every line and refuses to draw if anything differs or the draw already exists.
- `master_seed = int(sha256(PREREG_TRACKS.md bytes)[:16], 16)`; each family's seed is
  `int(sha256(f"{master_seed}:{family}")[:16], 16)`.
- Within a family, units are sorted by unit id and shuffled with `random.Random(family_seed)`. Families with several
  units per group (EG1 per brand, F6 per network, M1 per campaign) shuffle the groups the same way and pick each group's
  unit with `random.Random(int(sha256(f"{master_seed}:{family}:{group}")[:16], 16))`: the store first, then its unit.
- Families are drawn scarcest first, in this fixed order: EG1, K3, IF6, J1, J2, IF5, IF4, K1, K2, F5, J4, J3, M3, then
  M2, M1, J6, F6, then F3, F2, F1. The store order follows supply per task on the regenerated lists (EG1 8 for 8, K3 24
  for 10, IF6 30, J1 and J2 72 for 20, IF5 38, IF4 53, K1 and K2 158 for 20, F5 83, J4 86, J3 111, M3 187). M2 takes
  all nine splits before M1, whose campaigns then exclude them. Programs come last, as the critique asks.
- Skips, each logged with its reason: a ledger key already used; a staging shop; F1, F2 and F3 at most four programs
  per network.
- Quotas: section 2. Every drawn unit is a task; no unit is kept or dropped because of any model's answer, or because
  of its naive answer.

### 8.3 Feasibility (dry run, 3 December 2026)

`draw_tracks.py --dry-run` ran the whole draw on 1,000 alternative seeds (`int(sha256(f"dry-run:{i}")[:16], 16)`),
without this file's hash and without writing a draw. Every family filled in 1,000 of 1,000 seeds. Eligible units left
unused after the whole draw, minimum over seeds (median): K3 1 (7), IF6 2 (8), IF5 7 (14), IF4 12 (20), J1 and J2 17
(26), J4 23 (33), F5 24 (35), J3 37 (47), K1 and K2 62 (74), M3 73 (88), M1 16 units (23), F3 116, F2 128, F1 175,
J6 153; EG1, M2 and F6 use every group. Aggregate report: `eligible/dryrun_report.json`.

### 8.4 Replacement

A task dropped under section 9.6 is replaced by the next unit in the same family's seeded walk that passes the same
rules (`draw_tracks.py --replace <task>`). The dropped unit's keys stay in the ledger. If the walk is exhausted the
family is reported short. EG1 replaces within the brand's other unit where one exists.

## 9. Build, checks and freeze

### 9.1 Pipeline

One pipeline per family, with a reviewer per task (the designs' recommendation, kept by the critique):
- network adapters (section 4), packers by pack type, a shared de-identification module;
- one `solve.py` per family that reads only the pack and applies the family's stated rules in commented steps;
- one `naive.py` per family with the named naive answers, run on every drawn task;
- per task the BUILD_STANDARD folder (`question.md`, `pack/`, `key/answer_key.json`, `key/solve.py`, `key/naive.py`,
  `key/derivation.md`, `key/meta.json`, `key/build.py`), plus `key/decisive_rows.csv`: for each graded field, the pack
  rows that decide it.

### 9.2 Reviewer (one agent per task)

Reads the question, the pack and the generated derivation. Checks: the parameters against the unit (zone, currency,
the IF4 prefix review, the J4 platform list, the EG1 record values); every free-text value that reaches the pack
(search terms used in 3 or more visits, page paths, campaign tags, flow and segment names, subjects, codes) for
personal or brand text; the pack size; that each mechanism in the derivation is present and correctly labelled B or A.
The reviewer never edits the wording.

### 9.3 Independent checkers

GPT-6.2 Astra and Gemini 4 Carbon each derive every task from `question.md` and `pack/` alone, without the key, the
derivation or `solve.py`. Agreement with the key is reported per family and per checker, by field and by task.

### 9.4 Adjudication (two adjudicators)

A field on which the key and either checker disagree goes to two adjudicators, who work independently from the
question, the pack and both derivations, and each return one verdict: the key is right; the checker is right; two
answers are defensible under the wording; or the records do not determine the answer.
- Both say the key is right: the key stands.
- Both say the checker is right: the family's `solve.py` is fixed, every task of the family is rebuilt, and both
  checkers re-check the fields that changed. A solver error is assumed to affect the whole family.
- Both say two answers are defensible, or that the records do not determine it: the task is dropped (9.6).
- Split verdicts: each adjudicator sees the other's reasoning once; if they still differ, the task is dropped.

### 9.5 Mate collection artifacts

Every mechanism in every derivation is labelled B or A as in section 5. Fields whose honest answer differs from the
naive one only through A mechanisms are marked in the key's `check_figures`.

### 9.6 Drops (Amendment-4 style)

A drawn task is dropped before any model runs only if (a) its builder or reviewer documents that the answer cannot be
determined from records a pack can hold, or that the parameter cannot be filled by its rule (IF4 prefix; an EG1 test
record edited inside the window; a pack over 40 MB after the standard columns), and an independent reviewer working
from the raw records confirms it; or (b) the adjudicators drop it under 9.4. Difficulty, messiness or an unusual
practice is never a reason. Every drop, its reason and the confirmation are published with the split, and the task is
replaced under 8.4.

### 9.7 Freeze and evaluation

- After adjudication and before any model run on these families, each task gets its own salt (32 random bytes). Its
  commitment is SHA-256(salt, `question.md`, the pack manifest of file names with their SHA-256, `answer_key.json`).
  All commitments are recorded in one freeze file, whose own hash is recorded before the first run. Salts are revealed
  after evaluation. A key that changes after an evaluation run voids that task's scores.
- Held-out packs reach models only through APIs whose terms exclude retention and training. They are never uploaded to
  a consumer chat app.

## 10. Rights: the condition each family ships under

| Source | Families | Condition for a real task |
|---|---|---|
| the store platform orders and the storefront pixel | F5, EG1, M3, IF4 to IF6, J1 to J4; K1 to K3 (credited values are the store platform order values) | written merchant consent covering benchmark use, derived and aggregated data included (the store platform's API terms from 27 Feb 2026), or counsel's written view that held-out evaluation is allowed |
| Network publisher reports | F1, F2, F3, F6 | counsel on each network's confidentiality terms, network by network |
| Extension and app events (activations, extension clicks) | F3, F6 | counsel on Chrome Web Store Limited Use and app-store policies; if not cleared, F3 and F6 do not ship as real tasks (their clicks include extension origins) |
| Fingerprint visitor ids (salted) | J3, J4, IF6 | counsel on Fingerprint's terms |
| Recipients matched by identity vendors (Audience Acuity, third-party sync) | EG1, M3, IF6 | counsel on the vendors' terms; held-out recipients cannot be filtered by match method |
| Form and storage captures on merchant pages (condition C3) | IF6 | counsel and product sign-off, else those sources leave the identity file (section 7.2) |
| Brand the flow platform data pulled with the brand's key | K1 to K3 | the flow platform's API terms and brand consent |
| Mate's own Customer.io messages | M1, M2 | a privacy-policy read for consumer-level records |
| Mate's own Search Console property | J6 | none beyond Google's terms |

- Before the draw: where clearance is known to be partial (consent from some merchants, counsel on some networks),
  the eligible lists are restricted to the cleared merchants or networks by an amendment made before the draw, and the
  dry run is repeated. No unit has been seen at that point.
- At the evaluation freeze (section 9.7): a drawn task ships as a real task only if every source its pack uses is
  cleared. Otherwise it is withheld from the real split, not replaced, and its real measurements are reported as
  aggregates; a family with no cleared task ships synthetic-only. If nothing beyond Google's terms and the
  privacy-policy read is in place, only J6, M1 and M2 ship as real tasks (29 tasks). After the draw, rights never
  change which units are drawn.
- Calibrating the synthetic counterparts on aggregates of the store platform app data is use too: the consent that unlocks the
  real tasks must cover the calibration tables, or the simulators' cards say they do not have it.
- No release text says Mate "holds usage rights" unless the signed consent exists.
- Noted, not gated by the critique: Cloudflare's bot scores reach packs only as the exported visit flag (J1 to J4) and
  the click's score and verified-bot flag (F3); the identity design asked counsel to confirm Cloudflare's terms allow
  that.

### 10.1 Rights status (updated 4 December 2026)

Mate's founder directed on 2 December 2026 that Mate holds usage rights to every source in the table above and that
consumer-level records may be used de-identified. On that direction every family is drawn and built, and held-out packs
are evaluated only through model providers' APIs, never consumer chat apps. The stores and brands whose records a task
uses are covered by signed licensing agreements with Mate, covering benchmark use, derived and aggregate data; Mate's
counsel has reviewed the sources and the platform-terms interplay and is comfortable with the uses this split makes.
For section 9.7, a source counts as cleared for evaluation and reporting; a source that is later found not cleared
withholds its tasks from the published real split, without replacement, and their measurements are reported only as
aggregates. A rights decision after the draw never changes which units are drawn.

## 11. Reporting

- Claims are made at track level only, each track having at least 30 tasks: Cashback and affiliate (47), Marketing and
  experiments (67), Identity and fraud (30), Journeys and search (50). Family results are descriptive.
- Intervals are task-clustered: a cluster bootstrap over tasks, stratified by family, 10,000 resamples, with all runs
  of a task kept together. Family solve rates also carry 95% Wilson intervals, labelled descriptive.
- For each family the card gives: tasks, the number of distinct stores, brands, programs, networks, campaigns or pages
  behind them, the source and its owner, and its rights status.
- The naive solver's accuracy is reported on every drawn task (by field and by task). Synthetic twins are never
  filtered by it.
- Fields driven by Mate collection artifacts are marked in every family score.
- Checker agreement (both checkers), adjudication outcomes and every dropped task with its reason are published.
- Network-wide base rates are stated over the stores connected in October 2026 (about 570 to 770 by measure), never
  over the 200,000-store cashback network. Packs are described as pseudonymised, not anonymous. Units are called units,
  with the number of independent ones.
- J4 and K1 measure different things ("what email and SMS sold" by tags and a device window, against the flow platform's own
  credit) and are never compared as one metric. IF4 and IF5 share mechanics with routine families R4, R5 and R7, which
  the paper discloses.

## 12. Changes from CRITIQUE.md, and why

1. **F1 gross, taken back and net (D8).** The critique took gross as the last amount shown before a reversal, decline
   or rejection. Pepperjam reverses only by cutting the amount in place, with no reversal status; FlexOffers cuts
   Pending rows to zero; digidip zeroes rows without a denial (networks_b 3.2 and 2.2, networks_c 3.3). Under the
   critique's wording each of these has two readings (reversal or amendment). Impact documents `IntendedPayout` as the
   payout before any modification (networks_a 1.3), and Awin keeps the pre-amendment amount. D8 therefore takes gross
   as the highest amount shown (counting those original amounts), counts every cut as taken back, and defines void
   statuses and corrections once for every network. A partial return now counts the same way whether a network shows
   it in place (Impact, Pepperjam) or as a separate entry (CJ, Rakuten, AvantLink).
2. **F1 and F2 month and currency day.** October is cut on the order date as each network's report writes it, with no
   conversion, instead of a [zone] parameter. FlexOffers documents no zone and writes different zones by program, and
   one Pepperjam program writes UTC (networks_b 2.3, 3.3); the written date gives every program one reading. Impact's
   written dates carry the Pacific offset, so the Impact cohort is the critique's.
3. **F2 close** is stated as a UTC instant per network (Impact 07:00, AvantLink 06:00, Pepperjam and FlexOffers 04:00,
   others 00:00 on 1 November), still the end of 31 October in the network's reporting zone.
4. **Network sentences** (section 4) replace builder-chosen closing sentences. The critique's digidip README sentence
   ("order times are on a 12-hour clock with correct dates") is replaced: the clock is digidip's own format and the
   pack carries its correct Unix times (networks_c 3.2). AvantLink adjustments are dated when entered, not on the
   order date as the design said (networks_c 1.2). Partnerize's order key is `conversion_reference`, not
   `advertiser_reference` (networks_c 2.2).
5. **Confirmed statuses** come from the vendors: Pepperjam `delayed` is confirmed (Mate's code and the design class it
   as pending); Rakuten is confirmed only when shown `Locked`, with the README caveat; AvantLink `Available` or
   `Paid`; digidip `validated` onward; FlexOffers `Approved` by stated rule.
6. **F3** keeps digidip out because about a fifth of its order times carry whole-hour offsets, not because of the
   12-hour clock. FlexOffers and Pepperjam order-time zones are measured per program by rule F3-Z and given in the
   pack. The critique's single-program rule is applied on Mate's network-program directory; after the ledger it binds
   no remaining program.
7. **F6 purchase link.** Awards record Mate's click id and Prism's transaction id, not the network's transaction key,
   so "the transaction recorded against it" is restated as the order whose entries carry the award's click reference.
8. **EG1.** The shopper key is the email each group record names: on 20 and 21 October all 44 records carrying an
   account id also carried the recipient's email (`prereg_sql/p05b_eg1_traits_email.csv`), so the account mapping and
   its rule are dropped. Units are kept clear of Mate's holdout-code changes (section 5.6), shortening one partner brand and
   the other to 26 October. Net sales is stated as the order's subtotal as things stand, which is what the
   critique's definition computes without line items, so it cannot be read through D4. [N] is the record's value at
   export.
9. **M1 and M2** fields are "opened" and "clicked", defined by Customer.io's flags (D9). The documentation does not
   support "opened by a person" (messaging 1.3); the critique asked for the field to be redefined by flags or dropped.
   M1 names the campaign by id only.
10. **K1 to K3:** delivered texts are the flow platform's delivered count; revenue is stated "before any refund, in US dollars"
    and K units are USD stores (one brand removed); orders are the flow platform's credited orders. K2's tie rule uses the
    alphabetical order of the export's ids.
11. **M2** version sets and windows are fixed by a rule before the hash and listed in `eligible/M2.csv`, not chosen by
    a per-task builder.
12. **IF4 and IF5** are orders-only (critique), so their eligibility no longer applies the identity-only base rules
    (pixel coverage, device-id coverage, 300 October orders). IF4's prefix follows a pre-registered family rule with a
    reviewer check; IF5's chain of links is closed to links among the fraud orders.
13. **IF6:** "cashback decided by now ... awards not yet decided counting as zero" becomes "cashback confirmed by now
    ... not yet decided or turned down counting as zero" (a turned-down award has no amount); codes match whatever
    their capitalisation; the identity file's source classes and the store-domain marker are described as Mate's code
    defines them (mate_code 1.3 to 1.6), not as "account login" or "Mate staff".
14. **J1** always carries the plus-sign and %20 sentence (fixed wording, not conditional). **J2** fixes "before the
    order" to the order's creation time in the export. **D2** names which orders override the automated flag.
15. **Store time zone** (critique 2.3) is a pre-registered eligibility rule (S5) with a measured threshold.
16. **The ledger** adds the base-rate study's held-out stores and the routine split's skipped stores. F5 falls from the
    critique's 90 to 83 eligible brands, K1 and K2 to 158, M3 to 187, IF6 to 30; IF4 (53) and IF5 (38) grow because the
    identity-only base rules no longer apply to them.
17. **Draw order** is recomputed from the regenerated lists: IF6 now comes before J1, J2, IF5 and IF4.
18. **Checks:** Gemini 4 Carbon joins GPT-6.2 Astra as a checker on every task, and adjudication uses two adjudicators.

## 13. Meanings that could not be verified, and how each is closed

| Meaning (source) | Closed by |
|---|---|
| CJ corrections repeat the order number (networks_a) | D8 rule: a negative entry is a correction to the order with the same number; README states CJ's flag is absent |
| Rakuten event flag in Mate's pulls (networks_a) | Rakuten sentence: each line once, whatever its event flag |
| Rakuten preliminary events never finalised | README note; the rule counts them |
| Rakuten final status | confirmed means `Locked`; README caveat |
| Rakuten date zone; Impact API zone; CJ and Impact web-report zones | dates as the report writes them (section 4) |
| Impact gross before reversal | D8: highest amount shown, counting the intended payout |
| Impact `M.` ids; `ClearedDate`; reversals before locking | each action is one order; `ClearedDate` used by no field; the latest pull's state |
| Rakuten commission currency | Rakuten sentence: the line's currency |
| CJ per-query limit; Rakuten retention | README notes |
| Awin `deleted`; amounts kept on declined rows | void list; D8 gross |
| FlexOffers zone | written dates for F1 and F2; rule F3-Z for F3 |
| FlexOffers Approved, Cancelled, isPaid | confirmed means Approved; Cancelled and Non-commissionable void; isPaid unused |
| FlexOffers alternating keys | FlexOffers sentence: latest modification date, then latest pull |
| FlexOffers order key | D8: one order number is one order |
| Pepperjam UTC programs | written dates for F1 and F2; rule F3-Z for F3 |
| Pepperjam `delayed` voidable; `unconfirmed` | delayed is confirmed (final-status phrase); unconfirmed is not confirmed |
| External job parameters (Awin, FlexOffers, Pepperjam) | README: times as pulled, zone from records |
| digidip final statuses; amounts on denied rows; order-time offsets | final-status phrase; D8; digidip sentence and digidip out of F3 |
| AvantLink final statuses; BONUS and ADJUSTMENT | final-status phrase; AvantLink sentence |
| Partnerize zone; mixed and rejected amounts; currency | written dates (UTC as delivered); Partnerize sentence |
| Customer.io "opened by a person"; proxied-only opens; synthetic opens from machine clicks; unflagged clicks | D9; fields renamed |
| Customer.io events per email; duplicate unsubscribes | "count each email and each person once" |
| Customer.io timestamp against event time | D11 and README |
| the flow platform date-label zone | "the month's days as the flow platform dates them"; README |
| the flow platform attribution settings | "the orders and revenue the flow platform credits, as they stand in this export"; no window named |
| the flow platform refunds and currency | "before any refund, in US dollars"; USD stores only |
| the flow platform recipients for repeat sends | K3 asks for messages counted as sent to recipients |
| Search Console multimodal rows; withheld-query value; canonical URL | J6 wording (rows with search type WEB; the URL exactly as reported); README |
| Customer.io webhook bot scoring (missing created events) | F5 counts from decisions; F6 months are after the 18 June exemption of the network webhook |
| `page_viewed` sources; the store platform login semantics; `pixel_cm_email` sources; scanner removal timing | IF6 source classes (section 7.2); identity from 1 Sep 2026; C3 applies to typed and form captures and to storage scans |
| Production deploy times | EG1 change-date rule |
| Duplicate decision rows | F5: first decision row |
| `checkmate_events` as Customer.io's export | F5 README |
| Holdout test edits | [N] as the record shows at export; an edit inside the window drops the task |
| Account-id exposure rows carrying the email | checked on 20 and 21 October (44 of 44); the pack uses the record's email |

## 14. Still open

Before the hash and the draw:
1. Rights: recorded in section 10.1 (signed licensing agreements; counsel reviewed). No restriction of the eligible lists.
2. Done on 3 December 2026: status line set to FINAL, freeze record written, `draw_tracks.py` run.

At build, before the evaluation freeze:
3. J6: compare one drawn page with the Search Console interface (Page filter on the exact URL, search type Web,
   1 to 31 October): clicks, impressions and position should match the pack's sums for search type WEB.
4. EG1: read each drawn test record (send percentage, dates, last update) from DynamoDB, read-only.
5. IF4: the reviewer's prefix check (section 5.13) for each drawn store.
6. the flow platform (optional): compare one brand-day's flow totals with the the flow platform interface to confirm the day label's zone.
   The wording does not depend on it.

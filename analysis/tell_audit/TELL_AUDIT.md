# Tell audit: V2.0 synthetic, V1 synthetic and real store packs

Question: can a model solve the synthetic tasks by spotting surface tells instead of doing the analysis, and how easily
can a synthetic store pack be told apart from a real one? Compared: the V2.0 public split (`bank_v2/public_r4`, 150
tasks, 16 stores, generator `storesim/`), the V1 dev split (`bank_v1_synth/dev`, 501 tasks, 41 stores, generator
`storesim21/`) and the 105 held-out real routine packs (`bank_v3_routine`, dropped tasks left out). Real results are
aggregates only; nothing here or under `results/` holds a real row, store name, merchant id or key value.

## Answer

1. **V2.0 was a labelled puzzle; V1 mostly is not, but it still carries tells.** With the V2.0 literal vocabulary
   (the `imported` tag, app id 580111, the eleven refund notes, the replacement gateways, tags and note shorthand), a
   face-value analyst solves **69 of 150 V2.0 tasks (46%, 95% CI 38-54%; 84% of fields)**, against 15 (10%) with no
   tells. On V1 dev the same vocabulary solves 43 of 378 tasks in the shared families (11%); the best keyword stems
   solve **72 (19%, CI 15-23%; 64% of fields)**, against 34 (9%) with no tells. On the 60 real routine tasks whose family
   matches (R1-R4) the tell solver scores **8 of 60 (13%) with the V2.0 vocabulary and 7 of 60 with the stems: exactly
   the no-tell score or below**. The V2.0 strings never fire on a real pack's decisive orders.
2. **Every reviewer-named V2.0 tell is gone from V1 as a literal string** (recall 0 to 0.6% on V1 truth), and most are
   gone as a keyword family too. Five survive as stems a model can learn from the public dev split: exchange orders
   (tag, `EXC-`/`X#####` code or an "Exchange credit" discount: precision and recall 1.00), set components (variant
   "Set piece", SKU `SETPC-`: 1.00/1.00), the "Post-purchase offer" discount title (0.79/1.00 for unpaid add-ons),
   lost-label staff notes (1.00/0.60) and the word "test" on unflagged test orders (0.62/0.97).
3. **A cheap classifier still tells every synthetic pack from every real one.** Cross-validated AUC is **1.00 for V2.0
   vs real** (logistic and forest; 95% CI 1.00-1.00) and **1.00 for V1 vs real** (forest 1.00, CI 1.00-1.00; logistic
   0.998, repeat range 0.98-1.00). After removing the 80 strongest of 120 features a forest still scores 0.985 on V1, and
   0.97 using only the 10 weakest: V1 stores are too alike one another, besides the specific tells below.
4. **Remaining tells (V1 vs real, single-feature AUC):** failed transactions with no `processed_at` (1.00), three
   fulfillment display statuses where real packs show about eight (1.00), three transaction error codes against about
   sixteen (0.99), refund notes that are too varied and never dominated by one note (0.98), few automatic-discount
   titles (0.97), no dominant tag (0.96), few distinct codes (0.95), no blank variant titles or product types (0.94),
   few tax-line titles (0.93), no orders sharing a creation second (0.93), tax on almost every order (0.91), few shipping
   titles (0.91); plus store-to-store homogeneity (one hour-of-day profile and one transit-time curve for every store),
   a quarter of stores in CAD where 1 of 105 real stores is not in USD, `#1234` order names everywhere (38 of 105 real
   packs use other formats), and the file list itself (refund and fulfillment line tables, payouts, disputes,
   `tracking_ids`, line-group columns that no real pack has).

## Build 2 (3 December): the V1 splits rebuilt

After this audit the V1 simulator was changed to remove the remaining tells (storesim21 build 2: `surface.py`, `export.py`,
`world.py`, `texts.py`; `storesim21/CALIBRATION_REPORT.md` has the surface table), and both V1 splits were rebuilt
(dev: worlds 1001-1041, 501 tasks; test: 41 secret seeds, 499 tasks). The V1 steps of this audit were rerun on the
new dev split with `TELL_AUDIT_BUILD=2`: outputs in `results/build2/`, cache in `<TELL_AUDIT_CACHE>/build2`; build 1's
files in `results/` are unchanged, and V2.0 and the real packs, which did not change, keep build 1's numbers. The
tables below carry a "build 2" column (or a build-2 row where versions are rows). All 41 rebuilt packs were again
re-exported from their seeds and byte-compared with the published packs (41 of 41 identical).

1. **The tell solver's gain is a quarter of build 1's.** On the 378 V1 dev tasks in the shared families, build 2 with no
   tells solves 49 (13%, CI 10-17%); build 1's stems solve 59 (16%), and stems refit to build 2's own vocabulary
   (`tells_b2`: every string in `surface.py`'s pools that names a free order, an add-on offer, a set discount or a test
   order, added to the build-1 stems, so at least as strong as what a reader of the public generator could write)
   solve 63 (17%, CI 13-21%): **+14 tasks (3.7 points), against +38 (10.1 points) in build 1**. Six of the 14 come from
   the one record rule (a label with no carrier scan was not taken), which needs no word; words add eight. Real R1-R4
   are unchanged (no gain).
2. **No single feature separates a build-2 pack from a real one** (strongest single-feature AUC 0.82, against 1.00 in
   build 1; features at 0.9 or more: 0, against 14). The listed tells now sit inside the real band: display statuses
   8 (real 8), error codes 16 (16), commonest refund note 46% (53%), automatic-discount titles 41 (39), commonest tag
   78% (79%), tax titles 686 (682), taxed orders 47% (56%), shipping titles 11 (10), failed transactions with a
   `processed_at` in every pack (as in every real pack). **A classifier over all 119 features still tells the packs
   apart**: logistic AUC 0.96 (CI 0.94-0.99, build 1 0.998), forest 0.995 (CI 0.99-1.00, build 1 1.00). The separation
   is now shallow: with the 80 strongest features removed the forest falls to 0.76 (build 1: 0.985) and the logistic to
   0.49.
3. **What still separates (single-feature AUC 0.7-0.82):** few manual-gateway payments (0.1% vs 1.8%), tags spread more
   evenly (entropy 0.65 vs 0.52), half a real pack's volume in the window (15 months of history in the same file size),
   more distinct products per order, no orders created more than a minute after they were placed, refund notes naming a
   mechanism word less often (36% vs 63%), shorter order notes, more partly refunded orders.
4. **Schema.** Build-2 packs have the real routine packs' ten tables and columns (no refund or fulfillment line tables,
   tracking ids, line-item groups or refund shipping columns; the optional line-item columns at the real packs'
   rates). The three card-processor families, which have no real counterpart, get the same order tables plus the
   processor's payout, balance and dispute tables in a separate `pack_payments` folder.

## Build 3 (3 December): the no-scan shortcut removed, store-level gaps closed

After build 2's audit the simulator was changed again (storesim21 build 3) and both V1 splits were rebuilt (dev: worlds
1001-1041, 500 tasks; test: 41 secret seeds, 497 tasks). The V1 steps were rerun with `TELL_AUDIT_BUILD=3`: outputs in
`results/build3/`, cache in `<TELL_AUDIT_CACHE>/build3`; build 1's and build 2's files are unchanged, and V2.0 and the
real packs keep build 1's numbers. The tables below carry a "build 3" column (or row). All 41 rebuilt dev packs were
re-exported from their seeds and byte-compared with the published packs (41 of 41 identical).

1. **The no-scan shortcut is gone.** In build 2 a label with no carrier scan was never taken, without exception, and
   that one rule gave 6 of the 14 solver gains. In build 3 a parcel counts as taken at its first tracking event or, if
   no event ever reached the store, when its label was made, unless its goods were sent again because it never left
   (the questions state this). Most labels with no event were taken: a carrier with no feed (a third of stores), a
   regional or marketplace carrier that reports only some parcels (a quarter), a feed that stopped for a few days, a
   partner abroad, or a single parcel whose tracking never synced. Per carrier, the share of labels 14+ days old with
   no event now matches base_rates_v1 (qB2): "other" carriers 54% (real 56%), Amazon 30% (28%), UPS 0.4% (0.5%), USPS
   1.0% (0.7%), FedEx 1.1% (1.2%), DHL 0.8% (1.8%); per store p10 / median / p90 0.1% / 2.3% / 56% (real 0.02% /
   0.75% / 60%). In the 41 dev worlds 93 of 21,803 such October labels were never collected (every one re-sent or
   printed again); the rest were taken. Reading the records with the stated rule (first event; else the label, unless
   a later order re-sent its goods) gives the key's taken time for all 913,971 fulfillments. A rule that fires on "no
   scan" alone is now wrong on decisive orders both ways: "no event = never taken" moves an answer in 189 of the 500
   dev tasks and "believe the label" in 16 (all ship-speed), and of the 38 support tickets about an order whose parcel
   has no tracking event, 24 are keyed taken and 14 not. **The no-scan rule alone now loses 6 tasks (43 -> 37) and
   gains none**, against +6 in build 2: a ticket whose label was never collected also needs the re-send found.
2. **Tells now cost more than they gain.** With no tells the analyst solves 43 of 378 (11%, CI 9-15%); with the V2.0
   literal vocabulary 37, the build-1 stems 29 (8%) and stems refit to build 3's own pools (`tells_b3`) 34 (9%). Used
   alone on top of no tells, only the unflagged-test words and the add-on title gain a task each.
3. **No single feature separates a build-3 pack from a real one** (strongest single-feature AUC 0.69, against 0.82 in
   build 2; features at 0.75 or more: 0, against 5); the eight store-level gaps build 2 left now sit in the real band
   (Part 3). **A classifier over all 119 features still tells the packs apart**: logistic AUC 0.923 (repeats 0.88-0.95,
   bootstrap CI 0.89-0.98; build 2 0.958), forest 0.991 (0.98-1.00; CI 0.99-1.00; build 2 0.995). With the 80
   strongest features removed the forest scores 0.87 (CI 0.85-0.94; build 2 0.76) and the logistic 0.50.
4. **Changes** (storesim21 `world.py`, `surface.py`, `families.py`, `support.py`, `families_ledger.py`, `catalog.py`;
   `CALIBRATION_REPORT.md` regenerated): exports start on 15 April 2026, so a store's October volume follows the real
   October distribution up to the 40 MB cap; wallets and BNPL show their display names, and third-party processors take
   part of the app-made, web and cross-border payments at some stores; marketplace orders may carry no gateway or the
   buyer's method; each store has its own tag shape; apps create some orders minutes or hours after they were placed;
   refunds that are not returns mostly name their reason and partial returns are noted as partial refunds; some
   stores' ops apps write long order logs; price adjustments and return fees are rarer, some stores refund shipping on
   full returns, and wholesale drafts are paid when completed except at stores on payment terms.

## Data and truth

- Each synthetic world was rebuilt from its seed in its own process (`worlds.py`), re-exported and byte-compared with
  the published pack: orders, transactions, refunds, fulfillments and line items are identical for all 16 V2.0 and all
  41 V1 dev worlds. Ground truth is the simulator's own record of what happened (order kind, `truth` flags, each
  payment's `real_money`, refund kinds, each fulfillment's `really_shipped` and `feed`), as export ids.
- Real packs: per-pack rule hits, and two kinds of reference. Task level: the mechanism catalogue
  (`analysis/mechanisms/task_mechanisms.csv`, built from the derivations) says which tasks have each mechanism.
  Order level: the decisive orders the builders name in each `key/derivation.md`, extracted by keyword segments
  (`derivations.py`; heuristic, see caveats).

## Part 1: rule tells

### 1a. The reviewers' tells

Window for the text and geography rows: orders created 1 September to 29 November 2026 (UTC), which every real pack holds.

| Tell | Measure | V2.0 (16) | V1 dev (41) | V1 build 2 (41) | V1 build 3 (41) | Real (105) |
|---|---|---|---|---|---|---|
| `imported` tag = unscanned label | packs with an import tag | 11 | 0 | 0 | 2 | 2 |
| | import-tagged orders with a no-scan label | 100% | (none tagged) | (none tagged) | 1.3% | 69% |
| | no-scan orders that carry the import tag | 98.5% | 0% | 0% | 0.3% | 0.9% |
| | imported orders (truth) with a no-scan label | 100% | 27.5% | 27.2% | 32.1% | n/a |
| One exchange app id (580111) | packs with source 580111 in the window | 15 | 0 | 0 | 0 | 0 |
| | distinct numeric app-id sources, pooled | 2 | 36 | 36 | 35 | 123 |
| 11 refund-note strings | distinct refund notes, whole packs (incl. blank) | 11 of 12,584 refunds | 17,576 of 53,860 | 12,427 of 53,164 | 8,858 of 57,365 | n/a |
| | distinct per 100 noted refunds, window | 0.3 | 69 | 38 | 21 | 48 |
| | median share of a pack's refund notes naming a mechanism | 74% | 21% | 36% | 49% | 63% |
| Customer-note sentences | distinct order notes per 100 noted orders | 2 | 60 | 38 | 41 | 59 |
| | noted orders carrying one of the 12 commonest notes | 62% | 10% | 27% | 25% | 29% |
| Gateways that name the mechanism | packs with a replacement-named gateway | 13 | 0 | 0 | 0 | 0 |
| 7 support texts | distinct tickets after replacing ids, items, dates, amounts | 9 of 192 | 340 of 492 | 338 of 488 | 340 of 492 | n/a |
| | tickets in the 5 commonest texts | 82% | 32% | 31% | 30% | n/a |
| Gapless order numbers | packs with no gap | 16 | 16 | 16 | 16 | 36 |
| | median share of consecutive numbers with a gap | 0 | 0.15% | 0.17% | 0.09% | 0.17% |
| Only USD and US | packs not in USD | 0 | 11 (CAD) | 1 (CAD) | 1 (CAD) | 1 |
| | packs shipping anything abroad | 0 | 25 | 25 | 26 | 70 |
| 7 reused catalogues | title clusters (Jaccard >= 0.3) / packs | 7 / 16 | 41 / 41 | 41 / 41 | 41 / 41 | 105 / 105 |
| | median best title overlap with another pack | 1.00 | 0.04 | 0.015 | 0.011 | 0.003 |
| 30 states | shipping regions over all packs | 30 | 71 | 72 | 72 | 276 |
| | median regions per pack | 30 | 54 | 56 | 59 | 60 |
| Identical export timestamps | largest group of packs sharing the last order's timestamp | 6 | 1 | 1 | 1 | 2 |

The V2.0 numbers reproduce the reviews (11 refund strings, 98% of the no-scan mass tagged `imported`, one exchange app,
30 states, six packs ending on one timestamp). V1 removes each of them. Two over-corrections appear: V1's refund notes
are now more varied than real ones (69 vs 48 distinct per 100), and V1 has 11 Canadian-dollar stores where the real
split has one non-USD store.

### 1b. One surface rule per mechanism

Precision and recall against simulator truth, pooled over worlds (unit in brackets). "Lit." is the V2.0 literal
string or id; "stem" is the keyword family. Real: packs where the rule fires at all; share of the orders the builders
named for that mechanism that the rule flags; share of tasks whose catalogue lists the mechanism (present) or not
(absent) where it fires. Full table: `results/part1_rules.csv` (build 2: `results/build2/part1_rules.csv`). In build 2
the five surviving generator stems are gone: exchange orders carry an exchange word at about half the stores (the
store's own tag), lost-label notes are rare (recall 0.05), the add-on title and the set piece fire on nothing, and
"test" marks about half the unflagged test orders (stores name them in their own words) at precision 0.44. In build 3
the no-scan rule itself stops being a tell: a label with no carrier event is a never-collected label for 525 of 109,674
such orders (precision 0.005), because most labels with no event were taken (no feed, a courier that reports only
some parcels, an outage, a parcel whose tracking never synced); "Carrier with no scan feed" now means a parcel taken
with no event reaching the store. Refund notes name their reason more often, so the price-adjustment stem drowns in
partial-refund notes on returns (precision 0.02).

| Mechanism (unit) | Rule | V2.0 P / R | V1 P / R | V1 build 2 P / R | V1 build 3 P / R | Real: packs firing; named orders flagged; fires present / absent |
|---|---|---|---|---|---|---|
| Typed payment on a free replacement (order) | lit.: replacement gateway, tag or note shorthand | 1.00 / 1.00 (499) | 0.01 / 0.13 (8) | 0.09 / 0.43 (7) | 0.05 / 0.10 (10) | 0 of 105; 0 of 221 |
| | stem: free/no charge/reship/resend/replac... | 0.36 / 1.00 | 0.004 / 0.75 | 0.01 / 1.00 | 0.01 / 0.80 | 43; 8%; 65% / 32% |
| | lit. gateway name alone | 1.00 / 0.21 | none fire | none fire | none fire | 0 |
| Genuine phone payment (order) | lit.: the five phone notes | 1.00 / 0.94 | 1.00 / 0.0003 | 1.00 / 0.0006 | 1.00 / 0.00001 | 0 |
| Exchange order (order) | lit.: source 580111 / tag `exchange` / code `EXC-######` | 1.00 / 1.00 each | - / 0; 1.00 / 0.0004; 1.00 / 0.34 | - / 0 each | - / 0; 1.00 / 0.0004; - / 0 | 2, 5, 0 packs; 0 of 253 |
| | stem: exchange tag, code or discount title | 1.00 / 1.00 | **1.00 / 1.00** | 1.00 / 0.51 | 1.00 / 0.56 | 45; 26%; 89% / 25% |
| Swap recorded as refund (refund) | lit.: "Exchanged through returns portal" | 1.00 / 1.00 | 1.00 / 0.0004 | 1.00 / 0.0004 | none fire | 0 |
| | stem: exchange/swap/exch | 1.00 / 1.00 | 1.00 / 0.04 | 0.08 / 0.05 | 0.07 / 0.07 | 25; 2%; 43% / 15% |
| Failed refund (order) | lit.: "Refund retried" | 1.00 / 0.53 | - / 0 | 1.00 / 0.02 | - / 0 | 0 |
| | stem: retry/reprocess/reissue | 1.00 / 0.53 | 1.00 / 0.03 | 0.50 / 0.02 | 1.00 / 0.05 | 2; 0 of 120 |
| | record check: a REFUND transaction failed | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 39; 20%; 96% / 19% |
| Price adjustment (refund) | lit.: "Price adjustment", "Price match - sale price" | 1.00 / 1.00 | 1.00 / 0.006 | 1.00 / 0.007 | 1.00 / 0.04 | 2; 0 of 251 |
| | stem | 1.00 / 1.00 | 0.94 / 0.29 | 0.97 / 0.30 | 0.02 / 0.53 | 61; 9%; 67% / 38% |
| Line marked sent, never shipped (order) | lit.: tag "Backorder - not shipped" or its refund note | 1.00 / 0.78 | 0 / 0 | 0 / 0 | none fire | 0 |
| | stem: backorder/never shipped/OOS | 1.00 / 0.78 | 0.03 / 0.18 | 0.05 / 0.22 | 0.03 / 0.28 | 67; 7%; 68% / 62% |
| Label never scanned (order) | no-scan label, not tagged `imported` | 0.38 / 1.00 | 0.16 / 1.00 | 0.17 / 1.00 | **0.005 / 0.95** | 96 of 96; 50%; 100% / 100% |
| | lit.: note "Label never picked up by carrier" | 1.00 / 1.00 (resent labels) | - / 0 | - / 0 | - / 0 | 0 |
| | stem: label never scanned / no carrier scan | 1.00 / 1.00 | **1.00 / 0.60** | 0.98 / 0.05 | 0.92 / 0.02 | 3; 1% |
| Imported history (order) | lit.: tag `imported` / source 294517 | 1.00 / 1.00 | - / 0 | - / 0 | - / 0 | 0 / 11 packs; 0 of 43 |
| | record check: created over a day after placed | 0.98 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.99 / 0.96 | 30; 33%; 72% / 8% |
| Unpaid add-on (order) | "Post-purchase offer" discount + declined sale | 0.83 / 1.00 | **0.79 / 1.00** | 1.00 / 0.02 | 1.00 / 0.03 | 0 lit., 2 stem; 0 of 44 |
| Set sold as pieces (line) | variant "Set piece" / SKU `SETPC-` | 1.00 / 1.00 | **1.00 / 1.00** | none fire | none fire | 0 of 100 |
| Unflagged test order (order) | stem: "test" in tag, note, code or title | n/a (none) | **0.62 / 0.97** | 0.44 / 0.56 | 0.12 / 0.46 | 53; 11%; 69% / 40% |
| Goods kept or lost (refund) | stem: keep/kept/never arrived/lost | n/a | 0.52 / 0.56 | 0.81 / 0.55 | 0.98 / 0.55 | 80; 13%; 89% / 66% |
| Cancelled only by refund (order) | stem: refund note says cancel, order not flagged | n/a | 0.85 / 0.25 | 0.79 / 0.23 | 0.64 / 0.21 | 62; 11%; 70% / 52% |
| Partner order on invoice (order) | stem: tag invoiced/wholesale/net 30 | n/a | 0.05 / 0.25 | 0.02 / 0.25 | 0.02 / 0.27 | 28; 1% |
| Carrier with no scan feed (fulfillment) | carrier Other/Amazon Logistics/blank | n/a | 0.15 / 1.00 | 0.49 / 1.00 | 0.56 / 0.80 | 87 |

Reading: in V2.0 every frequent mechanism had a word or an id that named it, at precision 1.00. In V1 the literal
strings are gone, the free-replacement trap itself is nearly gone (8 instances in 41 stores: most replacements are now
$0 orders), and a keyword list for it flags about 220 genuine orders for every true one. The rules that survive in V1
(bold) are surface features of the generator, not of real stores: none of them fires on the real orders the builders
named, except the generic exchange rule (26%) and "test" (11%). In the real packs the V2.0 app ids occur as sources
(294517 in 11 packs, 580111 in 2) but never on the orders their V2.0 meaning would predict.

## Part 2: the tell solver

**Design** (`solver.py`, `real_solver.py`). A face-value analyst follows the question's stated definitions with the
obvious columns (the store's time zone, `processed_at`, shipping after discounts, customer history from the orders,
the 7-day approval rule, refund records, the Shop Cash rule when stated) and believes every record: a recorded payment
is money, a refund record is a return, a fulfillment is a parcel taken, an order is cancelled or a test only if flagged,
Paid means paid, a set's pieces are units. Tells then override that belief for the instances they flag and nothing
else: free orders (replacement gateways, tags and notes, exchange app ids, tags, codes and titles), refunds named as
swaps, kept goods or retries, labels never picked up, backorders, unflagged tests, post-purchase lines, set pieces,
import tags. The one record rule both tell modes use, "a label with no carrier scan was not taken unless an import tag
excuses it", is also run alone (`scan_only`). No mode reconciles amounts or matches records to each other. Graded with
`harness/grade.py` (a task passes only if every field is right).

On V1 the no-tell analyst reproduces the generator's own trap-blind answer on 1,555 of 1,995 fields (78%) of the 296
non-support tasks; the other fields are where it follows the question's definitions on purpose (it passes all 9
card-approval tasks the trap-blind answer fails, and computes customer history from orders rather than the count
column). Results by task: `results/part2_synthetic_tasks.csv`; base check: `results/validate_base_v1.csv`.

| Split (tasks) | No tells | No-scan rule only | + V2.0 literal tells | + keyword stems | + build-2 refit stems |
|---|---|---|---|---|---|
| V2.0 public (150) | 15 (10%), fields 56% | 15 (10%), 57% | **69 (46%), 84%** | 20 (13%), 52% | - |
| V1 dev, the 10 shared families (378) | 34 (9%), 59% | 41 (11%), 62% | 43 (11%), 62% | **72 (19%), 64%** | - |
| V1 dev build 2, the 10 shared families (378) | 49 (13%), 57% | 55 (15%), 59% | 57 (15%), 59% | 59 (16%), 59% | **63 (17%), 59%** |
| V1 dev build 3, the 10 shared families (378) | **43 (11%), 56%** | 37 (10%), 55% | 37 (10%), 55% | 29 (8%), 53% | 34 (9%), 53% (refit to build 3) |
| Real R1-R4, matching families (60) | 8 (13%), 29% | 8 (13%), 28% | 8 (13%), 28% | 7 (12%), 21% | - |
| Real R5-R6, related families (30) | 5 (17%), 70% | 5 (17%), 70% | 5 (17%), 70% | 3 (10%), 57% | - |

Families: R1 month-end close = `monthly_close`, R2 sales tax = `sales_tax`, R3 shipping speed = `ship_speed`, R4 new
and returning = `new_vs_returning`; R5 money back (cash basis) is related to `refunds_scorecard` (order basis) and R6
discount codes to `welcome_codes`. R7 has no synthetic counterpart. On real packs the V2.0 vocabulary changed no answer
except through the no-scan rule (13 R3 tasks) and in one R4 pack where app id 580111 occurs, with no change in score;
the stems changed 65 of 90 answers and cost 40 fields net (20 on R1-R4).

Where the tells act (tasks each mechanism moves; solved with no tells -> with the version's best vocabulary):

| V2.0 (literal tells) | | V1 (stems) | | V1 build 2 (refit stems) | V1 build 3 (refit stems) |
|---|---|---|---|---|---|
| typed payment | 0/91 -> 34/91 | paid status (free orders shown Paid) | 0/222 -> 25/222 | 0/225 -> 8/225 | 0/228 -> 5/228 |
| set pieces | 0/15 -> 12/15 | set pieces | 0/28 -> 9/28 | 0/30 -> 1/30 | 0/30 unchanged |
| unscanned label | 0/4 -> 3/4 | unscanned label | 0/34 -> 7/34 | 0/31 -> 0/31 | 0/16 unchanged; no event = never taken (`no_feed`) 0/189 -> 4/189 |
| imported history | 0/40 -> 21/40 | unflagged test | 0/24 -> 4/24 | 0/15 -> 2/15 | 0/21 unchanged |
| failed refund | 0/41 -> 14/41 | failed refund / swap / typed payment | 0/20, 0/18, 0/6 -> unchanged | 0/11 -> 1/11, 0/15, 0/1 unchanged | 0/20, 0/17 unchanged, 0/10 -> 1/10 |
| swap | 0/45 -> 8/45 | cancelled by refund / kept goods | 0/96 -> 1/96, 0/48 -> 1/48 | 0/123 -> 1/123, 0/55 unchanged | 0/118 -> 1/118, 0/64 unchanged |
| add-on | 0/55 -> 7/55 | add-on | 7/58 -> 0/58 (the stems break them) | 9/63 -> 3/63 | 6/66 -> 2/66 |

By family, the literal tells take V2.0 `refunds_scorecard` from 0 to 16 of 16, `sale_review` from 0 to 13, `ship_speed`
from 0 to 12. In V1 the stems help `sale_review` (0 to 13, the "Set piece" tell), `ship_speed` (0 to 9) and support
(9 to 25 of 82), and hurt `sales_tax` (14 to 7), where a keyword list marks genuine orders as free. What tells cannot
fix in either version (failed refunds never retried, items added by an order edit, lapsed checkouts, swaps without a
note) needs the records read; the reviewers' 84-94% for frontier models on V2.0 includes that reading, so 46% is what
the tells alone are worth, not an estimate of model behaviour.

Which tells carry the solves (`results/part2_ablation_summary.csv`): every tell but one group, and the solved tasks
that are lost against all tells.

| Tell group dropped | V2.0, literal (69 solved) | V1, stems (72 solved) | V1 build 2, the same stems (59 solved) | V1 build 3, the same stems (29 solved) |
|---|---|---|---|---|
| Free orders: replacement gateways, tags and notes; exchange ids, tags, codes and titles; gift titles | 47 | 24 | 3 | 0 |
| No-scan rule with import tags, lost-label notes, backorder tags | 7 | 21 | 9 | 1 |
| Set pieces ("Set piece", `SETPC-`) | 12 | 9 | 0 | 0 |
| Unflagged-test words | (none in V2.0) | 8 | 4 | 1 |
| "Post-purchase offer" lines | 9 | 7 | 0 | 1 |
| Refund-note tells (swap, kept goods, retry) | 8 | 1 | 0 | 0 |
| Resend links in notes, cancel notes | 2 | 5 | 3 | 1 |

One group alone adds little in either version (the free-order group alone: 25 V2.0 tasks; the test words alone: 8 V1
tasks), because most tasks need several mechanisms right at once. In build 3 every group but two costs more than it
gains: with all stems the solver solves 29 tasks, against 43 with none; dropping the free-order words alone brings it to
41 and dropping the no-scan rule to 34. On their own (added to the no-tell analyst) only the test words and the
add-on title gain anything, one task each; the no-scan rule alone loses 6 and the free-order words alone 11.

## Part 3: pack realism classifier

**Features** (`features.py`): 121 cheap pack-level summaries over the common window: volume, basket, catalogue size and
concentration, price endings, statuses, cancel/test/edit shares, note and tag shares, diversity, concentration and
entropy, refund-note diversity and mechanism words, sources and app ids, gateway mix and manual share, transaction
failure and error-code variety, fulfillment display statuses, carriers, scans, lag and transit time, regions, countries
and currencies, discount codes and titles, tax and shipping titles, order-number gaps and name format, timestamp
regularity (whole-second stamps, duplicate creation times, hour entropy, weekends), customer counts. Two scope features
(how close the last order is to the export moment) and the column set are kept out: they describe how a pack was cut,
not the records. Missing columns are median-imputed in fold, with no missingness flags.

**Models**: L2 logistic regression on standardised features and a 300-tree random forest; repeated stratified 5-fold
(20 repeats). AUC = mean over repeats (repeat 2.5-97.5 percentiles) and a stratified bootstrap 95% CI on the
repeat-averaged out-of-fold scores.

| Comparison | Features | Logistic AUC (repeats; bootstrap CI) | Forest AUC (repeats; bootstrap CI) | Features alone >= 0.9 / >= 0.75 |
|---|---|---|---|---|
| V2.0 (16) vs real (105) | 121 | 1.000 (1.00-1.00; 1.00-1.00) | 1.000 (1.00-1.00; 1.00-1.00) | 25 / 63 |
| V1 dev (41) vs real (105) | 120 | 0.998 (0.98-1.00; 1.00-1.00) | 1.000 (1.00-1.00; 1.00-1.00) | 14 / 35 |
| V1 dev build 2 (41) vs real (105) | 119 | 0.958 (0.92-0.98; 0.94-0.99) | 0.995 (0.99-1.00; 0.99-1.00) | 0 / 5 |
| V1 dev build 3 (41) vs real (105) | 119 | 0.923 (0.88-0.95; 0.89-0.98) | 0.991 (0.98-1.00; 0.99-1.00) | 0 / 0 |

How deep the separation goes for V1 (`results/part3_depth.csv`): removing the 20, 40 and 80 strongest single features
leaves forest AUC 1.00, 1.00 and 0.985 (logistic 0.99, 0.96, 0.67). With only the 10 weakest features (each alone at
AUC <= 0.52) the forest still reaches 0.97 (CI 0.95-0.99): on 34 features the V1 stores' 10th-90th percentile band is
less than a quarter as wide as the real one (`results/part3_spread_v1_vs_real.csv`), so a forest learns the narrow
band V1 stores sit in. Permutation importance is zero for every single feature (any one can be dropped), so the
ranking below is by single-feature AUC (`results/part3_univariate_v1_vs_real.csv`). Build 2 (`results/build2/part3_depth.csv`):
removing the 20, 40 and 80 strongest features leaves forest AUC 0.97, 0.98 and 0.76 (logistic 0.88, 0.75, 0.49);
using only features that alone score below 0.6, the forest still reaches 0.96. Build 3 (`results/build3/part3_depth.csv`):
removing the 20, 40 and 80 strongest leaves forest AUC 0.98, 0.98 and 0.87 (CI 0.85-0.94; logistic 0.82, 0.72, 0.50);
with only the features that alone score below 0.6 (84 of 119) the forest reaches 0.98. No single feature carries the
separation any more (strongest 0.69), but the forest still finds it spread thinly over many.

**Remaining tells, V1 vs real** (median V1 vs median real; single-feature AUC):

| Tell | V1 | Real | AUC | Build 2 | AUC, build 2 | Build 3 | AUC, build 3 |
|---|---|---|---|---|---|---|---|
| Transactions with no `processed_at` (failed ones) | 4.0% (1.7-5.0%) | 0% in all 104 packs | 1.00 | 0% in all 41 | (no variance) | 0% in all 41 | (no variance) |
| Distinct fulfillment display statuses | 3 (3-5) | 8 (up to 10) | 1.00 | 8 (7-9) | 0.56 | 9 (7-10) | 0.66 |
| Distinct transaction error codes | 3 (3-4) | 16 (up to 22) | 0.99 | 16 (10-20) | 0.51 | 17 (11-20) | 0.57 |
| Commonest refund note's share of noted refunds | 3.5% | 53% | 0.98 | 46% (9-69%) | 0.61 | 42% (21-76%) | 0.60 |
| Distinct refund notes per noted refund | 0.91 | 0.28 | 0.97 | 0.37 | 0.66 | 0.20 | 0.55 |
| Distinct automatic-discount titles | 4 | 39 | 0.97 | 41 (16-105) | 0.54 | 54 (23-120) | 0.60 |
| Commonest tag's share of tagged orders | 25% | 79% | 0.96 | 78% (47-92%) | 0.54 | 78% (48-92%) | 0.54 |
| Distinct discount codes per 1,000 orders | 2.4 | 48 | 0.95 | 30 (13-70) | 0.63 | 28 (9-66) | 0.64 |
| Lines with a blank or default variant title | 0% | 18% | 0.94 | 21% | 0.52 | 15% | 0.51 |
| Lines with a blank product type | 0% | 2.7% | 0.94 | 1.2% | 0.56 | 5.9% | 0.53 |
| Distinct tax-line titles | ~98 | ~680 | 0.93 | ~686 | 0.52 | ~871 | 0.59 |
| Orders sharing their creation second with another | 0.08% | 1.5% | 0.93 | 0.2% (0-45%) | 0.65 | 0.4% (0.06-37%) | 0.58 |
| Orders with any tax | 93% | 56% | 0.91 | 47% (13-85%) | 0.55 | 51% (13-83%) | 0.54 |
| Distinct shipping-line titles | 4 | 10 | 0.91 | 11 | 0.52 | 11 | 0.53 |
| Tags containing a space | 0.8% | 45% | 0.90 | 36% | 0.55 | 44% | 0.52 |
| Too-uniform stores: hour-of-day entropy band (p10-p90) | 0.939-0.944 | 0.806-0.968 | 0.57 alone | 0.741-0.969 | 0.53 | 0.820-0.971 | 0.53 |
| Too-uniform stores: median transit days band | 3.25-3.36 | 1.86-4.66 | 0.50 alone | 2.02-4.77 | 0.51 | 1.98-4.79 | 0.51 |

Build 2: 1 of 41 dev stores sells in CAD; 12 of 41 mostly use an order-name format other than `#1234`; every table
and column of a build-2 pack occurs in the real routine packs (the three card-processor families get their extra
tables in `pack_payments`, outside the scanned pack);
build-2 single-feature AUCs are from `results/build2/part3_univariate_v1_vs_real.csv`, where no feature reaches 0.9
(strongest: manual-gateway share 0.82, tag entropy 0.77, window volume 0.77, products per order 0.76, created-to-placed
gaps 0.75). Build 3 (`results/build3/part3_univariate_v1_vs_real.csv`): no feature reaches 0.75; the build-2 list now
sits in the real band: manual-gateway share 2.3% (real 1.8%; AUC 0.53), tag entropy 0.51 (0.52; 0.52), window volume
119 orders a day (113; 0.52), products per 100 orders 1.9 (0.9; 0.60), orders created a minute or more after they
were placed 0.02% (0.02%; 0.54), refund notes naming a mechanism 49% (63%; 0.57), order-note length 38 characters (49;
0.62), partly refunded orders 1.3% (0.7%; 0.65), tracked fulfillments with no carrier event 4.1% (3.7%; 0.51). The
strongest are now source and discount shares (numeric app sources 0.69, order notes 0.69, partly fulfilled orders
0.68, discount applications per order 0.68, discounted orders 0.67).

Also: every V1 order name is `#1234` (38 of 105 real packs mostly use other formats); 11 of 41 V1 stores sell in CAD
(1 of 105 real stores is not in USD); a V1 pack holds 15 months, so its September-November volume is about half a real
pack's (median 4,498 vs 10,135 orders); and V1 packs carry tables and columns no real pack has (`refund_line_items`,
`fulfillment_line_items`, `balance_transactions`, `payouts`, `disputes`, `tracking_ids`, `line_item_group_*`,
refund shipping columns), so the file list alone identifies a synthetic pack.

V2.0 vs real separates on the same kinds of features and more: 30 shipping states, two-word product titles, tags spread
evenly over one fixed list, refund notes from a list of eleven, tax on 96% of orders.

## Caveats

- The tell solver's base is my face-value analyst. Its definitional choices (processed_at, shipping after discounts,
  history from orders, the stated approval rule) handle some mechanisms without any tell, which raises every mode's
  score equally; the tell effect is the difference between columns. A stronger analyst would score higher in every
  mode, and the reviewers' frontier-model numbers (84-94% on V2.0) include careful reading this solver never does.
- Two vocabularies only. The stems were written after reading both generators' text code (`storesim21/texts.py`
  included), so they are at least as strong as what a model learns from the public dev split; a model given dev keys
  and `SOLUTION.md` files could fit better stems for the five surviving tells.
- Real packs have no refund or fulfillment line tables; the real adapter estimates returned product value and
  "fully sent" from order-level columns, which is why R1, R3 and R4 score near zero in every mode. The tells' effect
  on real tasks (none from the V2.0 vocabulary, negative from the stems) does not depend on that.
- Named decisive orders on real packs come from a keyword extraction of free-text derivations: segments can mix
  mechanisms and some numbers may be counts, so these recalls are rough. The task-level catalogue rates are cleaner.
- V1's typed-payment trap has 8 instances in 41 worlds, so its precision and recall rest on very few cases.
- Classifier samples are small (16 V2.0 and 41 V1 packs against 105 real), and 23 real packs have no order notes and
  some lack tables their family did not need; those values are imputed. Real packs were de-identified by the builders
  (names scrubbed from free text, brand terms replaced), which can shift text features slightly; amounts, dates and
  structure were not changed. The V1 test split was not used.

## Files

Build 2: the same scripts with `TELL_AUDIT_BUILD=2` in the environment (`worlds.py v1`, `scan_packs.py`,
`part1_rule_tells.py`, `part2_synthetic.py`, `part2_report.py`, `validate_base.py`, `part2_ablation.py`,
`part3_classifier.py`, `part3_extra.py`) write to `results/build2/` and reuse build 1's V2.0 and real-pack scans; the
tell solver then also runs `tells_b2` (`rules.B2`, built from `storesim21/surface.py`'s pools), and reads build-2 packs,
which have no refund or fulfillment line tables, as `real_solver.py` reads real packs (product value refunded from the
order's subtotal less its current subtotal; an order fully sent when its status is Fulfilled and every fulfillment is
believed taken).

Build 3: the same scripts with `TELL_AUDIT_BUILD=3` write to `results/build3/` and run the refit stems as `tells_b3`
(`rules.B2` reads whichever `storesim21/surface.py` is current, so for build 3 it holds build 3's pools; the reason-led
refund phrasings build 3 adds are all inside the existing keyword stems, so the refit adds nothing there).
`results/build3/v20_mechanisms_moving_answer.json` is a copy of build 1's (V2.0 did not change).

Code in this folder; results in `results/`. Rerun with the qbank venv, in order: `worlds.py v20`, `worlds.py v1`
(rebuild and verify worlds, write truth to the scratchpad cache), `scan_packs.py`, `part1_rule_tells.py`,
`part2_synthetic.py`, `part2_real.py`, `part2_report.py`, `part2_ablation.py`, `validate_base.py`,
`part3_classifier.py`, `part3_extra.py`. Per-pack real outputs stay in the cache folder named in `common.py`
(`TELL_AUDIT_CACHE`), outside this folder.

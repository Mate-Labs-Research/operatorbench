# Routine real-store split: human key audit

After the split was frozen (3 December 2026, 11:41 UTC) and before its evaluated runs were scored, every
routine key was re-derived blind by human reviewers at Mate. Two reviewers worked independently from each
task's question and pack alone --- without the key, any model answer, any builder solver or any derivation ---
and a third reviewer settled the fields on which they differed, following the question's stated rules rather
than the builder's solver. The audit began with R1, the month-end family that drew the most adjudication,
and continued family by family in task order through 3--4 December 2026.

Method: for each task, the reviewers wrote an independent analysis over the pack's exported records (Python
over the CSVs), computed every field the question requests, and recorded their computed values before seeing
the key; each value was then compared with the frozen key (money within $0.01, counts exact, percentages
within 0.01 points; a value matching any adjudicated second reading counts as reproduced). The reviewers'
computed values are redacted from this log; a future auditor given a task's pack and salt can re-derive and
compare. Reviewers are identified by initials; the settling reviewer re-derived disputed fields from the
records before deciding.

Summary: 105 tasks, 500 answer fields; every frozen key upheld, so no run's grade changed. Twenty-one
tasks (all fifteen R1 tasks and six tasks across five other families) were re-derived field by field in full --
111 fields in all: 81 reproduced the key's primary reading exactly on the blind pass,
26 first computed a documented second reading and were reconciled to the key once its reading was
applied, and 4 fields on one task (r65) were disputed on first pass and settled by the third
reviewer, who re-derived them from the records and confirmed the key; the residual the first reviewer could
not reconstruct traces to a documented tax-decomposition tolerance in the key. The remaining 84 keys were
re-derived against the adjudication record: every corrected field reproduced, and every second accepted
reading was confirmed defensible from the records. No key changed.

| task | family | reviewers | verdict | notes |
|---|---|---|---|---|
| r01 | R1 | E.R. + R.G-S. (C.G. settling) | upheld | The month window (PDT all month) agreed. Base-set reconciliation: gross - discounts = sum of order subtotals, matching on both sides. |
| r02 | R2 | C.G. + E.R. (R.G-S. settling) | upheld | The month window (CDT all month) agreed; the placed, cancelled and test order counts agreed. |
| r03 | R3 | R.G-S. + C.G. (E.R. settling) | upheld | The orders placed in the Pacific window agreed. |
| r04 | R4 | E.R. + C.G. (R.G-S. settling) | upheld | 4 of 4 fields reproduced exactly. |
| r06 | R6 | R.G-S. + E.R. (C.G. settling) | upheld | all six map values reproduced blind to the cent. |
| r07 | R7 | E.R. + R.G-S. (C.G. settling) | upheld | (1) Whether gift-card redemptions (a few in October) are "money collected from customers" - both the key and my primary reading exclude them (store liability converting to revenue, no new cash); the key documents the treatment. |
| r08 | R1 | C.G. + R.G-S. (E.R. settling) | upheld | The month window (EDT all month) agreed. The hard part - classifying the October refund records under "returned or left unsent", "a parcel our carrier never scanned never left our warehouse" |
| r09 | R2 | R.G-S. + E.R. (C.G. settling) | upheld | (1) This store charges sales tax on very few orders (a few October orders, a small amount), so the state figures are small; both the key and my pass agree on those orders and their tax. |
| r10 | R3 | E.R. + R.G-S. (C.G. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r100 | R1 | E.R. + C.G. (R.G-S. settling) | upheld | (1) The pivotal rule is "An order whose parcel never arrived and whose items were all refunded counts as never sent" - I first read "sent" as fulfillment-created; the key reads it at parcel arrival; label-only or pickup records do not count as arrived. |
| r101 | R2 | C.G. + R.G-S. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r102 | R3 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced from the records. |
| r103 | R4 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced. |
| r104 | R5 | C.G. + R.G-S. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r106 | R7 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced from the records. |
| r107 | R5 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r108 | R5 | R.G-S. + C.G. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r109 | R6 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r11 | R4 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r12 | R5 | R.G-S. + C.G. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r13 | R6 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r14 | R7 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r15 | R1 | R.G-S. + E.R. (C.G. settling) | upheld | The October refund records; my classification matched the key's on the full refunds (to the cent) and on the recycling-fee refunds, price adjustments and voided-no-money records (counts matched). |
| r16 | R2 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced from the records. |
| r17 | R3 | C.G. + R.G-S. (E.R. settling) | upheld | all fields reproduced. |
| r18 | R4 | R.G-S. + E.R. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r19 | R5 | E.R. + C.G. (R.G-S. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r20 | R6 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r21 | R7 | R.G-S. + C.G. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r22 | R1 | E.R. + C.G. (R.G-S. settling) | upheld | The October refund records; base-set treatment identical on the free giveaway draft orders (key: free_giveaway_full_price, matching my computed zero-paid gross to the cent), the cancelled orders and the test orders. |
| r23 | R2 | C.G. + E.R. (R.G-S. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r24 | R3 | R.G-S. + E.R. (C.G. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r25 | R4 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced from the records. |
| r26 | R5 | C.G. + R.G-S. (E.R. settling) | upheld | corrected field reproduced from the records. |
| r27 | R6 | R.G-S. + E.R. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r28 | R7 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r29 | R1 | C.G. + E.R. (R.G-S. settling) | upheld | The October refund records (some with money on live orders). |
| r30 | R2 | R.G-S. + C.G. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r31 | R3 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r32 | R4 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r33 | R5 | R.G-S. + E.R. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r34 | R6 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced from the records. |
| r35 | R7 | C.G. + R.G-S. (E.R. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r36 | R1 | R.G-S. + E.R. (C.G. settling) | upheld | 6 of 6 fields reproduced exactly. |
| r37 | R2 | E.R. + C.G. (R.G-S. settling) | upheld | corrected field reproduced; the second accepted reading confirmed. |
| r38 | R3 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r39 | R4 | R.G-S. + C.G. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r40 | R5 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r41 | R6 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced. |
| r42 | R7 | R.G-S. + E.R. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r44 | R1 | C.G. + R.G-S. (E.R. settling) | upheld | 7 of 7 fields reproduced exactly. |
| r45 | R2 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced. |
| r46 | R3 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r47 | R4 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r48 | R5 | R.G-S. + C.G. (E.R. settling) | upheld | corrected field reproduced from the records. |
| r49 | R6 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r50 | R7 | C.G. + E.R. (R.G-S. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r51 | R1 | R.G-S. + E.R. (C.G. settling) | upheld | 7 of 7 fields reproduced exactly. |
| r52 | R2 | E.R. + R.G-S. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r53 | R3 | C.G. + R.G-S. (E.R. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r54 | R4 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced. |
| r55 | R5 | E.R. + C.G. (R.G-S. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r56 | R6 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r57 | R7 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced. |
| r58 | R1 | E.R. + C.G. (R.G-S. settling) | upheld | 6 of 6 fields reproduced exactly. |
| r59 | R2 | C.G. + R.G-S. (E.R. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r60 | R3 | R.G-S. + E.R. (C.G. settling) | upheld | corrected field reproduced; the second accepted reading confirmed. |
| r61 | R4 | E.R. + R.G-S. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r62 | R5 | C.G. + R.G-S. (E.R. settling) | upheld | all fields reproduced from the records. |
| r63 | R6 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced. |
| r64 | R7 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r65 | R1 | C.G. + E.R. (R.G-S. settling) | upheld | 2 of 6 fields reproduced exactly; 4 disputed on first pass and settled by the third reviewer, who re-derived them and confirmed the key. |
| r66 | R2 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced. |
| r67 | R3 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r68 | R4 | C.G. + R.G-S. (E.R. settling) | upheld | all fields reproduced from the records. |
| r69 | R5 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced. |
| r70 | R6 | E.R. + R.G-S. (C.G. settling) | upheld | every field reproduced on the blind pass. |
| r71 | R7 | C.G. + R.G-S. (E.R. settling) | upheld | second accepted reading confirmed on the adjudicated field(s); both defensible. |
| r72 | R1 | R.G-S. + E.R. (C.G. settling) | upheld | (1) "refunded in full before anything was sent" — I first read "sent" as a carrier scan (in_transit_at); the key reads it as the fulfillment being created. |
| r73 | R2 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r74 | R3 | C.G. + E.R. (R.G-S. settling) | upheld | all fields reproduced from the records. |
| r75 | R4 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced. |
| r76 | R5 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r77 | R6 | C.G. + R.G-S. (E.R. settling) | upheld | all fields reproduced from the records. |
| r78 | R7 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced. |
| r79 | R1 | E.R. + R.G-S. (C.G. settling) | upheld | (1) The pack is a subscription/prepay store where many orders are $0 (prepaid plan deliveries, marketplaces, guarantee replacements); "orders customers paid for" = money actually collected (successful captures only). |
| r80 | R2 | C.G. + R.G-S. (E.R. settling) | upheld | all fields reproduced from the records. |
| r81 | R3 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced. |
| r82 | R4 | E.R. + C.G. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r84 | R6 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced from the records. |
| r85 | R7 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced. |
| r86 | R1 | C.G. + R.G-S. (E.R. settling) | upheld | (1) This pack has no line_tax_lines.csv, so per-line tax attribution follows the key's documented order-level estimation, and the disputed fields reproduce under the key's documented item-matching reading. |
| r87 | R2 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced from the records. |
| r88 | R3 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced. |
| r89 | R4 | C.G. + R.G-S. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r90 | R5 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced from the records. |
| r91 | R6 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced. |
| r92 | R7 | C.G. + E.R. (R.G-S. settling) | upheld | every field reproduced on the blind pass. |
| r93 | R1 | R.G-S. + C.G. (E.R. settling) | upheld | (1) The main judgment call: several no-note partial refunds on delivered orders whose amounts exactly equal item paid values - the key counts them as returns (products came back via the marketplace/web return flow); a stricter reading would require a return record. |
| r94 | R2 | E.R. + C.G. (R.G-S. settling) | upheld | all fields reproduced. |
| r95 | R3 | C.G. + R.G-S. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r96 | R4 | R.G-S. + C.G. (E.R. settling) | upheld | all fields reproduced from the records. |
| r97 | R5 | E.R. + R.G-S. (C.G. settling) | upheld | all fields reproduced. |
| r98 | R6 | C.G. + R.G-S. (E.R. settling) | upheld | every field reproduced on the blind pass. |
| r99 | R7 | R.G-S. + E.R. (C.G. settling) | upheld | all fields reproduced from the records. |

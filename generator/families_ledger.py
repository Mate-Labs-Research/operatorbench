"""Card processor families: payout reconciliation, disputes opened in a quarter, and the effective processing-fee
rate, asked over the ledger in ledger.py. Each family gets (w, r) and returns a question in families.py's shape,
plus "params" (the period asked about); keys come from the ledger's truth.

Trap mechanisms. Like families.MECHANISMS, each names something a careless reader believes; a family recomputed
with a mechanism in families.IGNORE gives the answer of a solver who falls for it. On import this module appends
its mechanisms to families.MECHANISMS, so build21.py's trap-blind answer and solution notes cover them.
- failed_payout: a payout the bank rejected is taken as landed on its due date, and the money it returned inside
  a later payout is left untraced.
- payout_sent: payouts are dated by the day they were sent, not the day they landed, and their summary columns are
  taken as the month's card activity.
- payout_month: the card sales in a month's payouts are taken as that month's own orders.
- dispute_fee: dispute costs are read from the disputed amounts alone, without the dispute fees.
- order_date: card charges are dated by the day the order was placed, not the day the card was charged.
The disputes family also honours families' own failed_refund and swap: a refund record whose money never went
back, or a swap recorded as a refund, taken as a refund.

naive_answers(w, task) recomputes a task with every mechanism believed (store time kept): what an analyst who
trusts the payout summary columns, statuses and dates gets.
"""

from __future__ import annotations

import datetime as dt
import random

import families as F
from families import MONTHS, answer_block, fmt_day, int_field, money_field, month_bounds, pct_field, tzname
from ledger import (DISPUTE_FEE, PROCESSOR, Ledger, dollars, export_time, get_ledger, local_date,
                    write_ledger_tables)
from world import HISTORY_START, World

LEDGER_MECHANISMS = ["failed_payout", "payout_sent", "payout_month", "dispute_fee", "order_date"]
for _m in LEDGER_MECHANISMS:
    if _m not in F.MECHANISMS:
        F.MECHANISMS.append(_m)

COUNTRY_NAMES = {"US": "the United States", "CA": "Canada"}
QUARTER_NAMES = {1: "first", 2: "second", 3: "third", 4: "fourth"}


def ignored(mechanism: str) -> bool:
    return mechanism in F.IGNORE


def export_phrase(w: World) -> str:
    t = export_time(w).astimezone(dt.timezone.utc)
    return f"{t:%H:%M} UTC on {fmt_day(t.date())}"


def last_complete_month(w: World) -> tuple[int, int]:
    d = local_date(w, export_time(w))
    return (d.year, d.month - 1) if d.month > 1 else (d.year - 1, 12)


def words(prompt: str) -> int:
    """Words in a prompt's prose, before the answer block."""
    return len(prompt.split("Answer with a JSON object")[0].split())


# ---------------------------------------------------------------- payout reconciliation


def payout_answer(w: World, L: Ledger, y: int, m: int) -> dict:
    """Cents: what landed in the bank in the month, and what it was made of."""
    start, end = month_bounds(y, m)

    def counted(p):
        if p.status == "paid":
            return True
        if p.status == "failed":
            return ignored("failed_payout")
        return ignored("payout_sent")  # in transit: only a reader going by the day sent counts it

    day = (lambda p: F.local_day(w, p.issued_at)) if ignored("payout_sent") else (lambda p: p.arrival_date)
    chosen = [p for p in L.payouts if start <= day(p) <= end and counted(p)]
    out = dict(payouts=len(chosen), deposited=sum(p.amount_c for p in chosen), month_sales=0, earlier_sales=0,
               fees=0, refunds=0, chargebacks=0)
    for p in chosen:
        for b in L.contents(p, expand=not ignored("failed_payout")):
            if b.type == "charge":
                if ignored("payout_month") or F.local_day(w, b.order.processed_at) >= start:
                    out["month_sales"] += b.amount_c
                else:
                    out["earlier_sales"] += b.amount_c
                out["fees"] += b.fee_c
            elif b.type == "refund":
                out["refunds"] -= b.amount_c
            elif b.type in ("dispute", "dispute_reversal"):
                out["chargebacks"] -= b.amount_c
            elif b.type == "dispute_fee" and not ignored("dispute_fee"):
                out["chargebacks"] -= b.amount_c
    return out


def payout_task(w: World, params: dict) -> dict:
    L = get_ledger(w)
    y, m = params["year"], params["month"]
    label, tz, cur = f"{MONTHS[m]} {y}", tzname(w), L.cfg.currency
    a = payout_answer(w, L, y, m)
    fields = [
        money_field("deposited", dollars(a["deposited"]),
                    f"the total of the payouts that landed in our bank account in {label}, in {cur} to the cent"),
        money_field("card_sales_from_month_orders", dollars(a["month_sales"]),
                    f"card sales in those payouts on orders placed in {label}, in {cur} to the cent"),
        money_field("card_sales_from_earlier_orders", dollars(a["earlier_sales"]),
                    f"card sales in those payouts on orders placed before {label}, in {cur} to the cent"),
        money_field("processing_fees", dollars(a["fees"]),
                    f"processing fees the processor kept on those card sales, in {cur} to the cent"),
        money_field("refunds", dollars(a["refunds"]), f"refunds taken out of those payouts, in {cur} to the cent"),
        money_field("chargebacks", dollars(a["chargebacks"]),
                    f"chargebacks taken out of those payouts, net of money won back, in {cur} to the cent "
                    f"(negative if more came back than was taken)"),
    ]
    prompt = (
        f"I'm tying out our card processor's deposits for {label} against the bank statement. Take every payout that "
        f"actually landed in our bank account during {label} ({tz} time) and break it down for me. A payout the bank "
        f"rejected never landed; its money counts in whichever later payout delivered it.\n\n"
        f"Card sales are the full amounts charged to customers' cards, before fees. Split them by the day the order "
        f"was placed ({tz} time): in {label}, or earlier. Refunds are money paid back to customers' cards. Chargebacks "
        f"are what customers' banks took back on disputed charges plus the processor's dispute fees, less anything "
        f"returned to us on disputes we won. Report money taken out of the payouts as positive amounts, in {cur}.\n\n"
        + answer_block(fields))
    return {"family": "payout_reconciliation", "title": f"Card payouts that landed in {label}", "prompt": prompt,
            "fields": fields, "params": dict(params),
            "tests": "Payouts by the day they landed; a rejected payout's sales reach the bank inside a later payout; "
                     "payouts carry the previous month's sales; dispute fees sit apart from disputed amounts."}


def payout_reconciliation(w: World, r: random.Random):
    L = get_ledger(w)
    options = []
    for y, m in F.eligible_months(w, (2026, 5), last_complete_month(w)):
        start, end = month_bounds(y, m)
        landed = L.payouts_arrived(start, end)
        if len(landed) < 2:
            continue
        returned = any(b.type == "payout_failure" for p in landed for b in p.items)
        disputed = any(b.type == "dispute_fee" for p in landed for b in L.contents(p))
        options.append(((y, m), returned, disputed))
    if not options:
        return None
    both = [ym for ym, a, b in options if a and b]
    either = [ym for ym, a, b in options if a or b]
    pool = both if both and r.random() < 0.85 else (either or [ym for ym, _, _ in options])
    y, m = r.choice(pool)
    return payout_task(w, {"year": y, "month": m})


# ---------------------------------------------------------------- disputes opened in a quarter


def refunded_before(L: Ledger, d) -> tuple[bool, int]:
    """Had we refunded money to the customer's card on the order before the dispute opened? (yes/no, cents)."""
    o = d.order
    hit, amount = False, 0
    for b in L.refunds:
        if b.order is o and b.created_at < d.opened_at:
            hit, amount = True, amount - b.amount_c
    for ref in o.refunds:
        if ref.created_at >= d.opened_at:
            continue
        if ignored("swap") and ref.kind == "exchange":
            hit = True
        if ignored("failed_refund"):
            for t in ref.txns:
                if t.kind == "REFUND" and t.status == "FAILURE" and t.gateway == PROCESSOR:
                    hit, amount = True, amount + round(t.amount * 100)
    return hit, amount


def quarter_bounds(y: int, q: int):
    return dt.date(y, 3 * q - 2, 1), month_bounds(y, 3 * q)[1]


def dispute_answer(w: World, L: Ledger, start: dt.date, end: dt.date) -> dict:
    fee = 0 if ignored("dispute_fee") else DISPUTE_FEE
    period = [d for d in L.disputes if start <= F.local_day(w, d.opened_at) <= end]
    lost = [d for d in period if d.status == "lost"]
    still = [d for d in period if d.is_open]
    out = dict(opened=len(period), lost=len(lost), lost_cost=sum(d.amount_c + fee for d in lost), open=len(still),
               open_amount=sum(d.amount_c for d in still), refunded=0, refunded_cost=0)
    for d in period:
        hit, before = refunded_before(L, d)
        if hit:
            out["refunded"] += 1
            out["refunded_cost"] += before + d.amount_c + fee - (d.amount_c if d.status == "won" else 0)
    return out


def dispute_task(w: World, params: dict) -> dict:
    L = get_ledger(w)
    y, q, so_far = params["year"], params["quarter"], params["so_far"]
    start, end = quarter_bounds(y, q)
    tz, cur = tzname(w), L.cfg.currency
    if so_far:
        end = local_date(w, export_time(w))
        label = f"this quarter so far ({fmt_day(start)} through now)"
        window = f"from {fmt_day(start)} through now"
    else:
        label = f"the {QUARTER_NAMES[q]} quarter of {y}"
        window = f"from {fmt_day(start)} through {fmt_day(end)}"
    a = dispute_answer(w, L, start, end)
    fields = [
        int_field("disputes_opened", a["opened"], "disputes opened in the period"),
        int_field("disputes_lost", a["lost"], "how many of them we have lost"),
        money_field("lost_cost", dollars(a["lost_cost"]),
                    f"what the lost ones cost us, disputed amounts and dispute fees together, in {cur} to the cent"),
        int_field("disputes_still_open", a["open"], "how many of them are still open"),
        money_field("still_open_amount", dollars(a["open_amount"]),
                    f"the disputed amounts on the open ones, in {cur} to the cent"),
        int_field("refunded_before_dispute", a["refunded"],
                  "how many were on orders where we had refunded money to the customer's card before the dispute opened"),
        money_field("refunded_before_dispute_cost", dollars(a["refunded_cost"]),
                    f"what those cost us in total, as described above, in {cur} to the cent"),
    ]
    prompt = (
        f"Chargebacks are on the board agenda. These records were exported at {export_phrase(w)}; treat that moment "
        f"as now.\n\n"
        f"Take every dispute a customer's bank opened against one of our card charges {window} ({tz} time). When a "
        f"dispute opens, the processor takes the disputed amount out of our balance and charges us a dispute fee; if "
        f"we win, the disputed amount comes back but the fee does not. A dispute that hasn't been decided yet is "
        f"still open.\n\n"
        f"1. How many disputes were opened, and how many of those have we lost?\n"
        f"2. What have the lost ones cost us, disputed amounts and fees together?\n"
        f"3. How many are still open, and how much money is riding on them (their disputed amounts)?\n"
        f"4. How many were on orders where we had already refunded money to the customer's card before the dispute "
        f"opened, and what have those cost us in total: the card refunds paid on those orders before the dispute, "
        f"plus the disputed amounts and fees, less anything won back?\n\n"
        f"Amounts in {cur}.\n\n" + answer_block(fields))
    return {"family": "disputes_quarter", "title": f"Disputes opened in {label}", "prompt": prompt,
            "fields": fields, "params": dict(params),
            "tests": "Dispute fees are kept even on won disputes; open disputes in two statuses; refunds that failed "
                     "or were swaps do not make an order refunded; the store can lose twice."}


def disputes_quarter(w: World, r: random.Random):
    L = get_ledger(w)
    today = local_date(w, export_time(w))
    cy, cq = today.year, (today.month - 1) // 3 + 1
    options, weights = [], []
    for back, weight in ((0, 0.5), (1, 0.35), (2, 0.15)):
        y, q = cy, cq - back
        while q <= 0:
            y, q = y - 1, q + 4
        start, end = quarter_bounds(y, q)
        if start < HISTORY_START:  # build 3: the export starts in mid-April; a quarter must lie inside it
            continue
        so_far = back == 0
        if so_far:
            if (today - start).days < 45:
                continue
            end = today
        if w.cfg.migrated_on and start <= w.cfg.migrated_on + dt.timedelta(days=31):
            continue
        period = [d for d in L.disputes if start <= local_date(w, d.opened_at) <= end]
        if len(period) >= 3:
            options.append(({"year": y, "quarter": q, "so_far": so_far}, any(d.refunded_before_c > 0 for d in period)))
            weights.append(weight)
    if not options:
        return None
    # prefer a period with a dispute on an order we had already refunded
    rich = [(o, wt) for (o, hit), wt in zip(options, weights) if hit]
    pool = rich if rich and r.random() < 0.85 else [(o, wt) for (o, _), wt in zip(options, weights)]
    return dispute_task(w, r.choices([o for o, _ in pool], [wt for _, wt in pool])[0])


# ---------------------------------------------------------------- effective processing-fee rate


def fee_answer(w: World, L: Ledger, y: int, m: int) -> dict:
    start, end = month_bounds(y, m)
    if ignored("payout_sent"):  # the month's payouts, read from their own charges
        charges = [b for p in L.payouts if start <= F.local_day(w, p.issued_at) <= end for b in p.items
                   if b.type == "charge"]
    elif ignored("order_date"):
        charges = [c for c in L.charges if start <= F.local_day(w, c.order.processed_at) <= end]
    else:
        charges = [c for c in L.charges if start <= F.local_day(w, c.created_at) <= end]
    gross = sum(c.amount_c for c in charges)
    fees = sum(c.fee_c for c in charges)
    return dict(charges=len(charges), gross=gross, fees=fees, rate=100.0 * fees / gross if gross else 0.0,
                abroad=sum(c.amount_c for c in charges if c.rate == "cross_border"))


def fee_task(w: World, params: dict) -> dict:
    L = get_ledger(w)
    y, m = params["year"], params["month"]
    label, tz, cur = f"{MONTHS[m]} {y}", tzname(w), L.cfg.currency
    home = COUNTRY_NAMES.get(L.cfg.home_country, L.cfg.home_country)
    a = fee_answer(w, L, y, m)
    fields = [
        money_field("card_charges", dollars(a["gross"]), f"the card charges, in {cur} to the cent"),
        money_field("processing_fees", dollars(a["fees"]), f"the processing fees on them, in {cur} to the cent"),
        pct_field("effective_rate_pct", a["rate"],
                  "the fees as a percentage of the card charges, to two decimals (2.95 means 2.95%)"),
        money_field("card_charges_shipped_abroad", dollars(a["abroad"]),
                    f"the card charges on orders shipped outside {home}, in {cur} to the cent"),
    ]
    prompt = (
        f"What are card payments really costing us? Take every payment our card processor collected in {label}, "
        f"online or in person, going by the day the card was charged ({tz} time). Use the full amounts charged, "
        f"before any refunds or chargebacks, and count only the processing fees the processor kept on those charges; "
        f"dispute fees are a separate cost and don't belong here.\n\n"
        f"1. How much did we charge to cards, and what did those charges cost us in processing fees?\n"
        f"2. What is that as an effective rate: the fees as a percentage of the card charges?\n"
        f"3. How much of the card charges were on orders shipped outside {home}, where we're based?\n\n"
        f"Amounts in {cur}.\n\n" + answer_block(fields))
    return {"family": "effective_fee_rate", "title": f"What card payments cost us in {label}", "prompt": prompt,
            "fields": fields, "params": dict(params),
            "tests": "Card charges by the day the card was charged; card processor only; cross-border and in-person "
                     "rates; fees are not returned on refunds."}


def effective_fee_rate(w: World, r: random.Random):
    L = get_ledger(w)
    options, rich = [], []
    for y, m in F.eligible_months(w, (2026, 5), last_complete_month(w)):
        start, end = month_bounds(y, m)
        month = [c for c in L.charges if start <= local_date(w, c.created_at) <= end]
        if len(month) < 20:
            continue
        options.append((y, m))
        later = any(local_date(w, c.order.processed_at) < start for c in month)  # charged after the order month
        if later and any(c.rate == "cross_border" for c in month):
            rich.append((y, m))
    if not options:
        return None
    y, m = r.choice(rich or options)
    return fee_task(w, {"year": y, "month": m})


# ---------------------------------------------------------------- registry and baselines


TASKS = {"payout_reconciliation": payout_task, "disputes_quarter": dispute_task, "effective_fee_rate": fee_task}
FAMILIES = [payout_reconciliation, disputes_quarter, effective_fee_rate]
TRACKS = {f.__name__: "finance" for f in FAMILIES}
for _f in FAMILIES:
    _f.track = "finance"


def rebuild(w: World, task: dict, ignore=()) -> dict:
    """The task's question for the same period, with the given mechanisms believed."""
    saved = set(F.IGNORE)
    F.IGNORE.clear()
    F.IGNORE.update(ignore)
    try:
        return TASKS[task["family"]](w, task["params"])
    finally:
        F.IGNORE.clear()
        F.IGNORE.update(saved)


def naive_answers(w: World, task: dict) -> dict:
    """What a careless analyst answers: payouts dated by the day sent and summed whatever their status, a rejected
    payout's returned money left untraced, a month's payouts taken as its own sales, chargebacks without dispute
    fees, failed refunds and swaps taken as refunds."""
    blind = [m for m in F.MECHANISMS if m != "store_time"]
    return {f["name"]: f["truth"] for f in rebuild(w, task, blind)["fields"]}


def write_tables(w: World, out_dir, ledger: Ledger | None = None) -> dict:
    """Write payouts.csv, balance_transactions.csv and disputes.csv into a pack (build21.py calls this)."""
    return write_ledger_tables(w, out_dir, ledger)

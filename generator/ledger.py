"""A card processor's ledger for a synthetic store: card charges with their processing fees, refunds to cards,
disputes (chargebacks) and the payouts that sweep the processor balance into the store's bank account.

Only money that moved through the store's own card processor appears: successful card charges and card refunds
on the "shopify_payments" gateway that really moved money. A payment typed in by staff (for instance to mark a
free replacement as paid), gift cards, PayPal (it settles to its own account), marketplace sales, cash and
payments brought over from an old platform never do.

    ledger = build_ledger(world)            # truth: every movement, dispute and payout, linked to orders
    ledger = get_ledger(world)              # the same, built once per world and export time
    tables = ledger_tables(world, ledger)   # rows visible at the export time for three CSV tables
    LEDGER_TABLES, LEDGER_DOCS              # table names and column docs, in export.py's style
    write_ledger_tables(world, pack_dir)    # the three CSVs plus their README sections, into a written pack

Money is held in integer cents. Every draw comes from random.Random streams seeded from the world's seed, never
from the world's own generator or the global random module, so building a ledger leaves the world untouched and
gives the same ledger every time.
"""

from __future__ import annotations

import csv
import datetime as dt
import pathlib
import random
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from world import EXPORT_AT, Order, Txn, World

UTC = dt.timezone.utc
PROCESSOR = "shopify_payments"  # the store's own card processor
CURRENCY = "USD"
HOME_COUNTRY = "US"
DISPUTE_FEE = 1500  # cents, charged when a dispute opens and kept even when the store wins
RATES = {  # rate: (share of the charge, fixed fee in cents); the fee is rounded half up to the cent
    "domestic": (Decimal("0.029"), 30),  # online, the order ships within the home country
    "cross_border": (Decimal("0.039"), 30),  # online, the order ships abroad
    "in_person": (Decimal("0.027"), 0),  # card present at the store's own point of sale
}
REASONS = ["fraudulent", "product_not_received", "product_unacceptable", "duplicate", "subscription_canceled",
           "unrecognized"]
NATURAL_REASONS = [("fraudulent", 38), ("product_not_received", 22), ("product_unacceptable", 14),
                   ("unrecognized", 12), ("duplicate", 7), ("subscription_canceled", 7)]
# A customer we had already refunded who disputes the charge as well (friendly fraud).
FRIENDLY_REASONS = [("product_not_received", 35), ("product_unacceptable", 25), ("fraudulent", 15),
                    ("unrecognized", 10), ("subscription_canceled", 10), ("duplicate", 5)]
WIN_RATE = {"fraudulent": 0.30, "product_not_received": 0.50, "product_unacceptable": 0.35, "duplicate": 0.55,
            "subscription_canceled": 0.45, "unrecognized": 0.40}  # when the store answers with evidence
ACTIVITY = ["charge", "refund", "dispute", "dispute_fee", "dispute_reversal", "payout_failure"]
TYPES = ACTIVITY + ["payout"]
TYPE_RANK = {t: i for i, t in enumerate(TYPES)}
OPEN_STATUSES = ("needs_response", "under_review")


# ---------------------------------------------------------------- small helpers


def to_cents(x: float) -> int:
    return int(round(x * 100))


def dollars(c: int) -> float:
    return c / 100


def money_c(c: int) -> str:
    """Cents as export.py writes money: two decimals, a minus sign for negatives."""
    return f"{'-' if c < 0 else ''}{abs(c) // 100}.{abs(c) % 100:02d}"


def iso(t: dt.datetime | None) -> str:
    """The same UTC timestamp format as export.py."""
    if t is None:
        return ""
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def local_date(w: World, t: dt.datetime) -> dt.date:
    return t.astimezone(w.zone).date()


def at_local(w: World, d: dt.date, hour: float) -> dt.datetime:
    h, m = divmod(int(round(hour * 60)), 60)
    return dt.datetime(d.year, d.month, d.day, h, m, tzinfo=w.zone).astimezone(UTC)


def end_of_day(w: World, d: dt.date) -> dt.datetime:
    return dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=w.zone).astimezone(UTC)


def add_business_days(d: dt.date, n: int) -> dt.date:
    """The n-th Monday-to-Friday day after d (d itself never counts)."""
    while n > 0:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n -= 1
    return d


def available_on(w: World, t: dt.datetime) -> dt.date:
    """Card activity can be paid out from the second business day after the day it happened (store time)."""
    return add_business_days(local_date(w, t), 2)


def export_time(w: World) -> dt.datetime:
    return getattr(w, "export_at", EXPORT_AT)


def home_country(w: World) -> str:
    return getattr(w.cfg, "country", None) or getattr(w.cfg, "home_country", None) or HOME_COUNTRY


def store_currency(w: World) -> str:
    return getattr(w.cfg, "currency", None) or CURRENCY


def destination_country(o: Order, home: str = HOME_COUNTRY) -> str | None:
    """Where the order ships: the order's own country (worlds without one ship within the home country)."""
    country = getattr(o, "ship_country", None) or o.truth.get("ship_country")
    if country:
        return country
    return home if o.ship_state else None


def rate_for(o: Order, home: str = HOME_COUNTRY) -> str:
    if o.kind == "pos" and o.ship_state is None:
        return "in_person"
    country = destination_country(o, home)
    return "cross_border" if country and country != home else "domestic"


def fee_for(amount: int, rate: str) -> int:
    share, fixed = RATES[rate]
    return int((Decimal(amount) * share).quantize(Decimal("1"), rounding=ROUND_HALF_UP)) + fixed


def placed_month(w: World, o: Order) -> tuple[int, int]:
    d = local_date(w, o.processed_at)
    return d.year, d.month


# ---------------------------------------------------------------- records


@dataclass
class LedgerConfig:
    schedule: str  # daily (every business day) | weekly_mon | weekly_fri
    transit_days: int  # business days from a payout being sent to it arriving in the bank
    payout_hour: float  # store time at which payouts are sent
    p_payout_fail: float  # share of payouts the bank rejects
    dispute_rate: float  # share of card charges disputed (store level, 0.3-0.9%)
    friendly_rate: float  # share of card-refunded orders whose customer disputes the charge as well
    p_respond: float  # the store answers a dispute with evidence
    home_country: str
    currency: str


@dataclass
class BalanceTxn:
    type: str  # see TYPES
    amount_c: int  # positive adds to the balance
    fee_c: int
    created_at: dt.datetime
    available_on: dt.date
    seq: int
    order: Order | None = None
    txn: Txn | None = None  # the charge or refund; for dispute rows, the disputed charge
    dispute: "Dispute | None" = None
    payout: "Payout | None" = None  # the payout that swept it; for a payout row, the payout itself
    source_payout: "Payout | None" = None  # payout_failure: the payout the bank rejected
    rate: str | None = None  # charges: domestic | cross_border | in_person
    id: str = ""

    @property
    def net_c(self) -> int:
        return self.amount_c - self.fee_c


@dataclass
class Dispute:
    order: Order
    charge: BalanceTxn
    amount_c: int
    reason: str
    opened_at: dt.datetime
    evidence_due_by: dt.datetime
    responded: bool
    submitted_at: dt.datetime | None
    outcome: str  # won | lost: the decision, which may come after the export time
    decided_at: dt.datetime
    friendly: bool  # deliberately opened after we had refunded the customer's card
    refunded_before_c: int  # card refunds on the order before the dispute opened
    status: str = ""  # as of the export time: needs_response | under_review | won | lost
    resolved_at: dt.datetime | None = None  # the decision, when visible at the export time
    rows: list = field(default_factory=list)
    id: str = ""

    @property
    def txn(self) -> Txn:
        return self.charge.txn

    @property
    def is_open(self) -> bool:
        return self.status in OPEN_STATUSES


@dataclass
class Payout:
    issued_at: dt.datetime
    issue_date: dt.date
    arrival_date: dt.date
    settle_at: dt.datetime  # when the money lands: the arrival date's morning, store time
    amount_c: int
    items: list  # activity balance transactions swept into this payout
    fails: bool = False  # truth: the bank rejects it
    failed_at: dt.datetime | None = None
    status: str = "in_transit"  # as of the export time: paid | in_transit | failed
    row: BalanceTxn | None = None  # its own payout balance transaction
    failure: BalanceTxn | None = None  # the payout_failure that returned its money, when visible
    id: str = ""


@dataclass
class Ledger:
    world: World
    cfg: LedgerConfig
    export_at: dt.datetime
    charges: list
    refunds: list
    disputes: list
    payouts: list
    rows: list  # every balance transaction visible at the export time, in id order
    pending: list  # activity not yet in any payout at the export time

    # ---- truth helpers for families

    def contents(self, p: Payout, expand: bool = True) -> list:
        """The activity a payout carries. With expand, money returned from a rejected payout is replaced by what
        that payout carried, so a payout's charges include the ones that reached the bank through it."""
        out = []
        for b in p.items:
            if expand and b.type == "payout_failure":
                out.extend(self.contents(b.source_payout, True))
            else:
                out.append(b)
        return out

    def payout_charges(self, p: Payout, expand: bool = True) -> list:
        """[(order, charge balance transaction, (year, month) the order was placed, store time)]."""
        return [(b.order, b, placed_month(self.world, b.order)) for b in self.contents(p, expand) if b.type == "charge"]

    def charges_by_placed_month(self, p: Payout, expand: bool = True) -> dict:
        out = {}
        for _, b, ym in self.payout_charges(p, expand):
            out[ym] = out.get(ym, 0) + b.amount_c
        return out

    @staticmethod
    def totals(items) -> dict:
        """Cents by type (amounts), plus fees and net."""
        out = {t: 0 for t in ACTIVITY}
        out["fees"] = out["net"] = 0
        for b in items:
            out[b.type] = out.get(b.type, 0) + b.amount_c
            out["fees"] += b.fee_c
            out["net"] += b.net_c
        return out

    def payouts_arrived(self, start: dt.date, end: dt.date) -> list:
        """Payouts that landed in the bank on a day in [start, end] (store time)."""
        return [p for p in self.payouts if p.status == "paid" and start <= p.arrival_date <= end]

    def disputes_opened(self, start: dt.datetime, end: dt.datetime) -> list:
        return [d for d in self.disputes if start <= d.opened_at < end]

    def describe(self) -> str:
        c = self.cfg
        sched = {"daily": "every business day", "weekly_mon": "weekly on Mondays", "weekly_fri": "weekly on Fridays"}
        return (f"payouts {sched[c.schedule]}, arriving {c.transit_days} business day(s) later, {c.p_payout_fail:.1%} "
                f"rejected by the bank; {c.dispute_rate:.2%} of card charges disputed")


# ---------------------------------------------------------------- building the ledger


def make_config(w: World) -> LedgerConfig:
    r = random.Random(w.cfg.seed * 6151 + 4049)
    schedule = r.choices(["daily", "weekly_mon", "weekly_fri"], [0.6, 0.2, 0.2])[0]
    return LedgerConfig(
        schedule=schedule,
        transit_days=r.choice([1, 2]),
        payout_hour=r.uniform(5.0, 7.5),
        p_payout_fail=r.uniform(0.012, 0.025) if schedule == "daily" else r.uniform(0.035, 0.06),
        dispute_rate=r.uniform(0.003, 0.009),
        friendly_rate=r.uniform(0.005, 0.012),
        p_respond=r.uniform(0.65, 0.85),
        home_country=home_country(w),
        currency=store_currency(w),
    )


class _Seq:
    def __init__(self):
        self.n = 0

    def __call__(self) -> int:
        self.n += 1
        return self.n


def _key(b: BalanceTxn):
    return b.created_at, TYPE_RANK[b.type], b.seq


def _card_activity(w: World, cfg: LedgerConfig, export_at: dt.datetime, seq: _Seq):
    charges, refunds = [], []
    for o in w.orders:
        for t in o.txns:
            if t.gateway != PROCESSOR or t.status != "SUCCESS":
                continue
            when = t.processed_at or t.created_at
            if when is None or when > export_at:
                continue
            if t.kind in ("SALE", "CAPTURE") and t.real_money:
                amount = to_cents(t.amount)
                rate = rate_for(o, cfg.home_country)
                charges.append(BalanceTxn("charge", amount, fee_for(amount, rate), when, available_on(w, when), seq(),
                                          order=o, txn=t, rate=rate))
            elif t.kind == "REFUND":  # the original fee is not given back
                refunds.append(BalanceTxn("refund", -to_cents(t.amount), 0, when, available_on(w, when), seq(),
                                          order=o, txn=t))
    charges.sort(key=_key)
    refunds.sort(key=_key)
    return charges, refunds


def _disputes(w: World, cfg: LedgerConfig, charges, refunds, export_at, seq: _Seq):
    seed = w.cfg.seed
    card_refunds, by_order = {}, {}
    for b in refunds:
        card_refunds.setdefault(b.order.id, []).append(b)
    for c in charges:
        by_order.setdefault(c.order.id, []).append(c)
    picked, taken = [], set()
    # Any charge can be disputed 7-75 days later, refunded orders included (so some refunded orders lose twice).
    for c in charges:
        if c.order.truth.get("unflagged_test"):  # staff testing with their own card do not dispute it
            continue
        rr = random.Random(f"ledger:{seed}:dispute:{c.txn.id}")
        if rr.random() >= cfg.dispute_rate:
            continue
        opened = c.created_at + dt.timedelta(days=rr.uniform(7, 75))
        if opened > export_at or c.order.id in taken:
            continue
        taken.add(c.order.id)
        picked.append((opened, c, False, rr))
    # Friendly fraud: a customer refunded to their card who disputes the charge as well.
    for oid, refs in card_refunds.items():
        if oid in taken or oid not in by_order or refs[0].order.truth.get("unflagged_test"):
            continue
        rr = random.Random(f"ledger:{seed}:friendly:{oid}")
        if rr.random() >= cfg.friendly_rate:
            continue
        opened = refs[0].created_at + dt.timedelta(days=rr.uniform(3, 40))
        charge = max(by_order[oid], key=lambda c: (c.amount_c, -c.seq))
        if opened > export_at or charge.created_at >= opened:
            continue
        taken.add(oid)
        picked.append((opened, charge, True, rr))

    disputes, rows = [], []
    for opened, c, friendly, rr in sorted(picked, key=lambda x: (x[0], x[1].seq)):
        o = c.order
        table = FRIENDLY_REASONS if friendly else NATURAL_REASONS
        reason = rr.choices([k for k, _ in table], [v for _, v in table])[0]
        if reason == "subscription_canceled" and not (o.kind == "subscription" or any(l.selling_plan for l in o.lines)):
            reason = "product_not_received" if friendly else "unrecognized"
        if c.rate == "in_person" and reason in ("product_not_received", "subscription_canceled"):
            reason = "unrecognized"
        due = end_of_day(w, local_date(w, opened) + dt.timedelta(days=rr.randint(8, 18)))
        responded = rr.random() < cfg.p_respond
        submitted = opened + (due - opened) * rr.uniform(0.15, 0.9) if responded else None
        if responded:
            decided = opened + dt.timedelta(days=rr.uniform(20, 75))
            outcome = "won" if rr.random() < WIN_RATE[reason] else "lost"
        else:  # no evidence: the bank rules for the cardholder once the deadline has passed
            decided = opened + dt.timedelta(days=rr.uniform(20, 30))
            outcome = "lost"
        before = -sum(r.amount_c for r in card_refunds.get(o.id, []) if r.created_at < opened)
        d = Dispute(o, c, c.amount_c, reason, opened, due, responded, submitted, outcome, decided, friendly, before)
        if decided <= export_at:
            d.status, d.resolved_at = outcome, decided
        elif responded and submitted <= export_at:
            d.status = "under_review"
        elif export_at < due:
            d.status = "needs_response"
        else:
            d.status = "under_review"
        avail = available_on(w, opened)
        d.rows.append(BalanceTxn("dispute", -d.amount_c, 0, opened, avail, seq(), order=o, txn=c.txn, dispute=d))
        d.rows.append(BalanceTxn("dispute_fee", -DISPUTE_FEE, 0, opened, avail, seq(), order=o, txn=c.txn, dispute=d))
        if d.status == "won":  # the disputed amount comes back; the fee does not
            d.rows.append(BalanceTxn("dispute_reversal", d.amount_c, 0, decided, available_on(w, decided), seq(),
                                     order=o, txn=c.txn, dispute=d))
        disputes.append(d)
        rows += d.rows
    return disputes, rows


def is_payout_day(cfg: LedgerConfig, d: dt.date) -> bool:
    if cfg.schedule == "daily":
        return d.weekday() < 5
    return d.weekday() == (0 if cfg.schedule == "weekly_mon" else 4)


def _payouts(w: World, cfg: LedgerConfig, activity, export_at, seq: _Seq):
    """Sweep the balance on schedule. Each payout takes every available, not yet paid movement; when they add up
    to zero or less the payout is skipped and they wait for the next one. A rejected payout's money comes back
    as a payout_failure movement, available at once, and goes out with the next payout."""
    seed = w.cfg.seed
    pending = sorted(activity, key=_key)
    payouts = []
    if not pending:
        return payouts, pending
    day = min(b.available_on for b in pending)
    last = local_date(w, export_at)
    while day <= last:
        if is_payout_day(cfg, day):
            rr = random.Random(f"ledger:{seed}:payout:{day.isoformat()}")
            issued = at_local(w, day, cfg.payout_hour) + dt.timedelta(seconds=rr.randint(0, 1800))
            if issued > export_at:
                break
            pool = [b for b in pending if b.available_on <= day and b.created_at <= issued]
            total = sum(b.net_c for b in pool)
            if pool and total > 0:
                arrival = add_business_days(day, cfg.transit_days)
                p = Payout(issued, day, arrival, at_local(w, arrival, 8.0), total, sorted(pool, key=_key))
                swept = {id(b) for b in pool}
                for b in pool:
                    b.payout = p
                pending = [b for b in pending if id(b) not in swept]
                p.row = BalanceTxn("payout", -total, 0, issued, day, seq(), payout=p)
                if rr.random() < cfg.p_payout_fail:
                    p.fails = True
                    p.failed_at = p.settle_at + dt.timedelta(hours=rr.uniform(0.5, 8.0))
                    if p.failed_at <= export_at:
                        p.failure = BalanceTxn("payout_failure", total, 0, p.failed_at, local_date(w, p.failed_at),
                                               seq(), source_payout=p)
                        pending.append(p.failure)
                payouts.append(p)
        day += dt.timedelta(days=1)
    for p in payouts:
        if p.fails and p.failed_at <= export_at:
            p.status = "failed"
        elif p.fails or p.settle_at > export_at:
            p.status = "in_transit"
        else:
            p.status = "paid"
    return payouts, pending


def build_ledger(w: World) -> Ledger:
    export_at = export_time(w)
    cfg = make_config(w)
    seq = _Seq()
    charges, refunds = _card_activity(w, cfg, export_at, seq)
    disputes, dispute_rows = _disputes(w, cfg, charges, refunds, export_at, seq)
    payouts, pending = _payouts(w, cfg, charges + refunds + dispute_rows, export_at, seq)
    for i, d in enumerate(disputes, 1):
        d.id = f"DP{i:07d}"
    payouts.sort(key=lambda p: p.issued_at)
    for i, p in enumerate(payouts, 1):
        p.id = f"PO{i:07d}"
    rows = charges + refunds + dispute_rows + [p.failure for p in payouts if p.failure] + [p.row for p in payouts]
    rows.sort(key=_key)
    for i, b in enumerate(rows, 1):
        b.id = f"BT{i:07d}"
    return Ledger(w, cfg, export_at, charges, refunds, disputes, payouts, rows, sorted(pending, key=_key))


def get_ledger(w: World) -> Ledger:
    """The world's ledger, built once per export time and kept on the world."""
    cached = w.__dict__.get("_ledger")
    if cached is None or cached.export_at != export_time(w):
        cached = build_ledger(w)
        w.__dict__["_ledger"] = cached
    return cached


# ---------------------------------------------------------------- export rows


LEDGER_TABLES = ["payouts", "balance_transactions", "disputes"]

LEDGER_DOCS = {
    "payouts": {
        "payout_id": "Id of the payout: a transfer of the card processor balance to the store's bank account.",
        "status": "paid (arrived in the bank account), in_transit (sent, not yet arrived) or failed (rejected by the "
                  "bank; the money went back to the processor balance).",
        "issued_at": "When the processor sent the payout (UTC).",
        "arrival_date": "The day the payout arrives, or was due to arrive, in the bank account (store time zone).",
        "amount": "Amount of the payout: the total net of the balance transactions it includes.",
        "currency": "Currency of the payout.",
        "charges_gross": "Card charges included in the payout, before fees.",
        "refunds_gross": "Refunds included in the payout (negative).",
        "fees_total": "Processing fees withheld from the charges included in the payout.",
        "adjustments_gross": "Other balance transactions included in the payout: dispute fees (negative) and money "
                             "returned from failed payouts (positive).",
        "disputes_gross": "Disputed amounts taken back (negative) and amounts returned on disputes won (positive) "
                          "included in the payout.",
    },
    "balance_transactions": {
        "balance_transaction_id": "Id of the balance transaction: one movement of money in the store's card processor "
                                  "balance.",
        "type": "charge (a card payment), refund (money paid back to a card), dispute (a disputed charge taken back), "
                "dispute_fee (the processor's fee for a dispute), dispute_reversal (a disputed amount returned when the "
                "store won), payout (money sent to the bank) or payout_failure (a failed payout's money returned to "
                "the balance).",
        "order_id": "The order, for card activity.",
        "transaction_id": "The order transaction (transactions.csv): the charge or refund itself, or the disputed charge.",
        "amount": "Amount before fees: positive adds to the balance, negative takes from it.",
        "fee": "Processing fee withheld.",
        "net": "Amount less fee.",
        "created_at": "When the movement happened (UTC).",
        "available_on": "The day the money can be paid out (store time zone): the second business day (Monday to "
                        "Friday) after card activity, the same day for money returned from a failed payout.",
        "payout_id": "The payout that included the movement (for a payout row, the payout itself). Blank while not yet "
                     "paid out.",
    },
    "disputes": {
        "dispute_id": "Id of the dispute (chargeback): a customer's bank reversing a card charge.",
        "order_id": "The order.",
        "transaction_id": "The disputed charge (transactions.csv).",
        "amount": "Amount disputed.",
        "reason": "Reason given by the customer's bank: fraudulent, product_not_received, product_unacceptable, "
                  "duplicate, subscription_canceled or unrecognized.",
        "status": "needs_response (waiting for the store's evidence), under_review (with the bank), won or lost.",
        "opened_at": "When the dispute was opened (UTC).",
        "evidence_due_by": "Deadline for the store's evidence (UTC).",
        "resolved_at": "When the bank decided the dispute (UTC); blank while it is open.",
    },
}


def summary(items) -> dict:
    """A payout's summary columns, in cents, over the activity it includes."""
    s = {"charges_gross": 0, "refunds_gross": 0, "fees_total": 0, "adjustments_gross": 0, "disputes_gross": 0}
    for b in items:
        if b.type == "charge":
            s["charges_gross"] += b.amount_c
        elif b.type == "refund":
            s["refunds_gross"] += b.amount_c
        elif b.type in ("dispute", "dispute_reversal"):
            s["disputes_gross"] += b.amount_c
        else:  # dispute_fee, payout_failure
            s["adjustments_gross"] += b.amount_c
        s["fees_total"] += b.fee_c
    return s


def ledger_tables(w: World, ledger: Ledger) -> dict:
    """Rows visible at the export time: {"payouts": [...], "balance_transactions": [...], "disputes": [...]}."""
    payouts = []
    for p in ledger.payouts:
        s = summary(p.items)
        payouts.append({
            "payout_id": p.id, "status": p.status, "issued_at": iso(p.issued_at),
            "arrival_date": p.arrival_date.isoformat(), "amount": money_c(p.amount_c),
            "currency": ledger.cfg.currency, **{k: money_c(v) for k, v in s.items()},
        })
    bts = []
    for b in ledger.rows:
        bts.append({
            "balance_transaction_id": b.id, "type": b.type, "order_id": b.order.id if b.order else "",
            "transaction_id": b.txn.id if b.txn else "", "amount": money_c(b.amount_c), "fee": money_c(b.fee_c),
            "net": money_c(b.net_c), "created_at": iso(b.created_at), "available_on": b.available_on.isoformat(),
            "payout_id": b.payout.id if b.payout else "",
        })
    disputes = []
    for d in ledger.disputes:
        disputes.append({
            "dispute_id": d.id, "order_id": d.order.id, "transaction_id": d.txn.id, "amount": money_c(d.amount_c),
            "reason": d.reason, "status": d.status, "opened_at": iso(d.opened_at),
            "evidence_due_by": iso(d.evidence_due_by), "resolved_at": iso(d.resolved_at),
        })
    return {"payouts": payouts, "balance_transactions": bts, "disputes": disputes}


def write_ledger_tables(w: World, out_dir, ledger: Ledger | None = None) -> dict:
    """Write the three tables as CSVs into a pack written by export.write_pack, and add their column docs to the
    pack's README in the same layout. Safe to call again on the same pack. Returns row counts."""
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    tables = ledger_tables(w, ledger or get_ledger(w))
    lines, counts = [], {}
    for name in LEDGER_TABLES:
        columns = list(LEDGER_DOCS[name])
        with open(out_dir / f"{name}.csv", "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(columns)
            for row in tables[name]:
                writer.writerow([row.get(c, "") for c in columns])
        counts[name] = len(tables[name])
        lines.append(f"## {name}.csv ({counts[name]:,} rows)\n")
        lines.extend(f"- `{c}`: {LEDGER_DOCS[name][c]}" for c in columns)
        lines.append("")
    readme = out_dir / "README.md"
    text = readme.read_text() if readme.exists() else ""
    marker = f"## {LEDGER_TABLES[0]}.csv ("
    if marker in text:  # written before: replace the earlier ledger sections
        text = text[: text.index(marker)]
    readme.write_text(text.rstrip("\n") + "\n\n" + "\n".join(lines) if text else "\n".join(lines))
    return counts

"""Question families. Each family turns a world into one question: the prompt a model sees and an answer key
computed from the world's ground truth (what really happened), never from the exported records.

Rules are stated in the operator's words. No prompt names a column, an app, a tag or a mechanism.
"""

from __future__ import annotations

import calendar
import datetime as dt
import random

from catalog import PROVINCE_NAMES, STATE_NAMES, TIMEZONES
from world import CREDIT_GATEWAYS, EXPORT_AT, Order, World, cents

MONTHS = {m: calendar.month_name[m] for m in range(1, 13)}

# Mechanisms a family can be told to ignore, to compute the answer a solver gets when it falls for one trap.
# Used only by attribution.py; the keys are always computed with IGNORE empty.
IGNORE: set = set()
# When True, items whose checkout card approval was never collected count as paid (the generous reading). Keys
# use the strict reading and accept the generous one as a second answer (build.py).
LENIENT = False
# When True, only approvals that have lapsed leave the checkout unpaid; one still waiting for capture counts as paid.
LAPSED_ONLY = False
MECHANISMS = ["typed_payment", "failed_refund", "swap", "addon", "unscanned", "false_fulfillment", "set_pieces",
              "imported", "store_time",
              # second round (Mate's real-store mechanism catalogue): what a status-trusting reader believes
              "cancel_refund",  # an order counts as cancelled only when it carries the cancel flag
              "test_flag",  # an order is a test only when it carries the test flag
              "kept_refund",  # every product refunded after sending was sent back, whatever the refund's note says
              "return_status",  # products count as returned only on orders whose return status shows a return
              "shop_cash",  # Shop Cash put back on a refund is store credit
              "no_feed",  # build 3: a parcel with no tracking event was never taken (whatever its carrier)
              "paid_status",  # an order is paid when its payment status says Paid (or partly paid or refunded)
              "approval_status",  # an approval can be captured while the order shows Authorized
              "shipping_basis",  # shipping charged is the order's shipping summary column (before shipping discounts)
              "order_count"]  # a customer is returning when their order-count column exceeds their orders since then
PAID_STATUSES = ("PAID", "PARTIALLY_PAID", "PARTIALLY_REFUNDED", "REFUNDED")

# Definitions the questions state (the same wording as Mate's held-out real-store questions; build 3 defines a parcel
# as taken by what the records can show, not by tracking events alone).
CANCELLED_DEF = ("An order counts as cancelled if it was cancelled, or if everything on it was refunded or taken off "
                 "before a carrier took any of it (a parcel is taken at its first tracking event, or, if no event ever "
                 "reached us, when its label was made, unless its items were sent again because it never left).")
TEST_DEF = "Test orders are orders our own team placed to try the store, whether or not they went through a test payment."
RETURN_READING = ("If we refunded a product after sending it, count it as sent back unless the refund's note says it "
                  "never arrived or the customer kept it.")
TAKEN_DEF = ("A parcel counts as taken at its first tracking event (in transit or delivered). Tracking does not reach "
             "us for every parcel: some couriers send us none or only some, a carrier's tracking has stopped reaching "
             "us for a few days at a time, and now and then one parcel's tracking never synced. So a parcel with no "
             "tracking event counts as taken when its label was made (or when we marked the order sent without "
             "tracking), unless its items were sent again on a later order because it never left; a label printed "
             "again counts from the new label's first event. A cancelled fulfillment is not a parcel.")


def fmt_day(d: dt.date) -> str:
    return f"{MONTHS[d.month]} {d.day}, {d.year}"


def export_phrase(w) -> str:
    """When the records were exported, as a prompt states it."""
    t = w.export_at.astimezone(dt.timezone.utc)
    return f"{t:%H:%M} UTC on {fmt_day(t.date())}"


def tzname(w: World) -> str:
    return TIMEZONES[w.cfg.tz]


def local_day(w: World, t: dt.datetime) -> dt.date:
    if "store_time" in IGNORE:
        return t.astimezone(dt.timezone.utc).date()
    return w.local(t).date()


def is_test(o: Order) -> bool:
    """A test order: the test flag, or (truth) an order staff placed to try the store without it."""
    return o.test or (bool(o.truth.get("unflagged_test")) and "test_flag" not in IGNORE)


def recorded_scan(f) -> dt.datetime | None:
    """When the carrier recorded the parcel in transit (or delivered), as the records stand at the export."""
    for t in (f.in_transit_at, f.delivered_at):
        if t is not None:
            return t
    return None


def taken_time(f) -> dt.datetime | None:
    """When a parcel counts as taken (TAKEN_DEF): its first tracking event; a parcel no event ever reached the store
    for (a courier that reports none or only some, a feed outage, one parcel's tracking that never synced, an order
    marked sent without tracking) when its label was made; never for a label no carrier collected (its items were
    sent again, or it was printed again: the new label's event counts) or a fulfillment the store cancelled.
    no_feed in IGNORE: the reader who takes a parcel with no tracking event as never taken."""
    if f.status != "SUCCESS" or not f.really_shipped:
        return None
    t = recorded_scan(f)
    if t is not None:
        return t
    if "no_feed" in IGNORE:
        return None
    return f.created_at


def emptied_before_sent(o: Order) -> bool:
    """Everything on the order was refunded or taken off (or all its money paid back) before a carrier took any of its
    parcels (taken_time). Computed once per order (and per reading of parcels with no event) from the world's records."""
    key = ("_emptied_before_sent", "no_feed" in IGNORE)
    hit = o.truth.get(key)
    if hit is None:
        hit = False
        refs = sorted((r for r in o.refunds if r.created_at <= o.export_at), key=lambda r: r.created_at)
        if refs and o.lines:
            left = {l.id: l.qty for l in o.lines}
            received = sum(t.amount for t in o.ok_txns(("SALE", "CAPTURE")))
            back, when = 0.0, None
            for r in refs:
                for rl in r.lines:
                    left[rl.line.id] = left.get(rl.line.id, 0) - rl.qty
                back += sum(t.amount for t in r.txns if t.kind == "REFUND" and t.status == "SUCCESS")
                if all(q <= 0 for q in left.values()) or (received > 0 and back >= received - 0.005):
                    when = r.created_at
                    break
            if when is not None:
                taken = [taken_time(f) for f in o.fulfillments if f.status == "SUCCESS"]
                hit = not any(t is not None and t <= when for t in taken)
        o.truth[key] = hit
    return hit


def is_cancelled(o: Order) -> bool:
    """Cancelled as the questions define it: flagged cancelled, or refunded or emptied in full before anything on it
    was sent."""
    if o.cancelled_at and o.cancelled_at <= o.export_at:
        return True
    if "cancel_refund" in IGNORE:
        return False
    return emptied_before_sent(o)


def shows_return(o: Order) -> bool:
    return o.return_status != "NO_RETURN"


def refund_is_return(o: Order, ref) -> bool:
    """Do the products on this refund count as returned (sent back, or never sent)? The questions' reading: a product
    refunded after it was sent counts as sent back unless the refund's note says it never arrived or the customer kept
    it; products refunded before they were sent were never sent."""
    if ref.kind in ("exchange", "removal", "retry"):
        return False
    if "return_status" in IGNORE:  # a status-trusting reader: returned only where the order shows a return
        return shows_return(o) or o.fulfillment_status == "UNFULFILLED"
    if ref.kind in ("kept", "lost"):  # truth: the goods did not come back; only a note says so
        return "kept_refund" in IGNORE or ref.note is None
    return True


def credit_gateway(gateway: str) -> bool:
    """Money back that is store credit (a gift card counts as store credit too)."""
    return gateway in CREDIT_GATEWAYS or (gateway == "shop_cash" and "shop_cash" in IGNORE)


def takes_shop_cash(w: World) -> bool:
    return any(t.gateway == "shop_cash" for o in w.orders for t in o.txns)


def store_sentences(w: World, free_goods=False) -> str:
    """Store-specific definitions a real question states as a closing sentence where its records need them.
    free_goods: say how products given free on a paid order count (families that report gross sales or units)."""
    out = []
    if any(o.truth.get("invoiced") for o in w.orders):
        out.append("Orders our retail partners send us through their ordering app are paid on invoice: count them as "
                   "paid, at their full total, although no payment is recorded on them.")
    if any(o.truth.get("gift_paid_ship") for o in w.orders):
        out.append("An order counts as paid if the customer paid anything for it, even if only its shipping"
                   + ("; products we gave free on such an order count at full price, with the free part as a "
                      "discount." if free_goods else "."))
    return (" " + " ".join(out)) if out else ""


def placed_at(o: Order) -> dt.datetime:
    return o.created_at if "imported" in IGNORE else o.processed_at


def placed_in(w: World, o: Order, start: dt.date, end: dt.date) -> bool:
    return start <= local_day(w, placed_at(o)) <= end


def money_in(o: Order) -> float:
    """Money the customer really paid on this order (a partner order billed by invoice: its total)."""
    if "typed_payment" in IGNORE:
        recorded = cents(sum(t.amount for t in o.ok_txns(("SALE", "CAPTURE")) if t.gateway != "bogus"))
        return cents(o.total_price) if o.status_paid and recorded == 0 else recorded
    return o.truth["money_in"]


def paid(o: Order) -> bool:
    """The customer really paid us something on this order."""
    if "paid_status" in IGNORE:
        return o.financial_status in PAID_STATUSES
    return money_in(o) > 0


def shipped_map(o: Order):
    """line id -> [(when a carrier took it, qty)]: the lines really in a parcel, taken as TAKEN_DEF reads the records
    (taken_time). Optionally believing labels never collected and app-made fulfillments."""
    out = {}
    for f in o.fulfillments:
        if f.status != "SUCCESS":
            continue
        if f.really_shipped:
            when = taken_time(f)
        elif f.in_transit_at is None and "unscanned" in IGNORE:
            when = f.created_at
        elif f.in_transit_at is not None and "false_fulfillment" in IGNORE:
            when = f.created_at
        else:
            continue
        if when is None:
            continue
        for l, q in f.lines:
            out.setdefault(l.id, []).append((when, q))
    return out


def money_back_refunds(o: Order):
    """Refund records whose money (or store credit) really reached the customer: their own transaction succeeded,
    or a later amount-only retry paid it."""
    out = []
    for r in o.refunds:
        if r.kind == "exchange" and "swap" in IGNORE:
            out.append(r)
            continue
        if r.kind in ("exchange", "removal", "retry"):
            continue
        if any(t.kind == "REFUND" and t.status == "SUCCESS" for t in r.txns) or getattr(r, "retried", None):
            out.append(r)
        elif "failed_refund" in IGNORE:
            out.append(r)
    return out


def money_back_date(r) -> dt.datetime:
    ok = [t.created_at for t in r.txns if t.kind == "REFUND" and t.status == "SUCCESS"]
    if ok:
        return min(ok)
    if getattr(r, "retried", None):
        return r.retried.created_at
    return r.created_at


def unpaid_lines(o: Order):
    """Lines the customer never paid for: a declined add-on removed after checkout."""
    if "addon" in IGNORE:
        return []
    out = [r.lines[0].line for r in o.refunds if r.kind == "removal"]
    if checkout_uncollected(o):  # the checkout's card approval was never collected; only later charges came in
        out += [l for l in o.lines if l.added == "checkout"]
    return out


def checkout_uncollected(o: Order) -> bool:
    """The checkout was paid by a card approval that has not been collected (lapsed, or still waiting for capture)
    and nothing else paid for it, although the order counts as paid through a separately charged line."""
    if LENIENT or not paid(o):
        return False
    auths = o.ok_txns(("AUTHORIZATION",))
    if not auths:
        return False
    captured = any(t.kind == "CAPTURE" and t.status == "SUCCESS" for t in o.txns)
    if captured:
        return False
    if LAPSED_ONLY:
        lapsed = any(t.kind == "CAPTURE" and t.status == "FAILURE" for t in o.txns) or (
            o.export_at - auths[0].created_at >= dt.timedelta(days=7))
        if not lapsed:
            return False
    late = [t for t in o.ok_txns(("SALE",)) if t.created_at > auths[0].created_at
            and abs(t.amount - auths[0].amount) < 0.005]  # an invoice or a hand-entered payment for the checkout
    return not late


def shipping_paid(o: Order) -> bool:
    return not checkout_uncollected(o)


def merch(line) -> bool:
    return line.product is not None and line.product.kind == "regular"


def answer_block(fields) -> str:
    lines = ["Answer with a JSON object with exactly these fields:"]
    for f in fields:
        lines.append(f"- \"{f['name']}\": {f['doc']}")
    return "\n".join(lines)


def money_field(name, truth, doc):
    return {"name": name, "type": "money", "truth": cents(truth), "doc": doc}


def int_field(name, truth, doc):
    return {"name": name, "type": "int", "truth": int(truth), "doc": doc}


def pct_field(name, truth, doc):
    return {"name": name, "type": "percent", "truth": round(truth + 1e-12, 2), "doc": doc}


def month_bounds(year: int, month: int):
    return dt.date(year, month, 1), dt.date(year, month, calendar.monthrange(year, month)[1])


def eligible_months(w: World, first=(2026, 6), last=(2026, 11)):
    out = []
    y, m = first
    while (y, m) <= last:
        if not w.cfg.migrated_on or dt.date(y, m, 1) > w.cfg.migrated_on + dt.timedelta(days=31):
            out.append((y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


# ---------------------------------------------------------------- F1 sales tax by state


def sales_tax(w: World, r: random.Random):
    if r.random() < 0.5:
        start, end, label = dt.date(2026, 7, 1), dt.date(2026, 9, 30), "the third quarter of 2026"
    else:
        y, m = r.choice(eligible_months(w, (2026, 7), (2026, 11)))
        start, end = month_bounds(y, m)
        label = f"{MONTHS[m]} {y}"
    by_state = {}
    fees = False
    for o in w.orders:
        if is_test(o) or not o.ship_state or o.ship_country != w.cfg.country or not placed_in(w, o, start, end) or not paid(o):
            continue
        skip = {l.id for l in unpaid_lines(o)}
        tax = sum(l.tax for l in o.lines if l.id not in skip) + (o.shipping_tax if shipping_paid(o) else 0.0)
        if any(t.title.endswith("Retail Delivery Fee") for t in o.shipping_tax_lines):
            fees = True
        for ref in money_back_refunds(o):
            tax -= sum(rl.tax for rl in ref.lines) + ref.shipping_tax
        by_state[o.ship_state] = by_state.get(o.ship_state, 0.0) + tax
    ranked = sorted((s for s in by_state if abs(by_state[s]) > 0.004), key=lambda s: -by_state[s])
    top = ranked[: r.choice([6, 8, 10])]
    canada = w.cfg.country == "CA"
    names, region = (PROVINCE_NAMES, "province") if canada else (STATE_NAMES, "state")
    fields = [money_field(f"sales_tax_{s.lower()}", by_state[s], names[s]) for s in top]
    other = sum(v for s, v in by_state.items() if s not in top)
    fields.append(money_field(f"sales_tax_other_{region}s", other, f"every other {region} together"))
    fields.append(money_field("sales_tax_total", sum(by_state.values()), f"all {region}s together"))
    for f in fields:
        f["doc"] += ", in USD to the cent"
    fee = ""
    if w.cfg.return_fee:
        fee = (" When we kept a return fee, it came out of the merchandise amount, so the tax on returned items was"
               " still given back in full.")
    region_word = "province" if canada else "state"
    intro = r.choice([
        f"I'm filing our sales tax returns for {label}.",
        f"Our accountant needs the sales tax figures for {label}.",
        f"Before we remit sales tax for {label}, I want to check the numbers.",
    ])
    ask = r.choice([
        f"For the orders placed from {fmt_day(start)} through {fmt_day(end)} ({tzname(w)} time), how much sales tax "
        f"did customers pay us in each {region_word}, as things stand today, so after taking off the tax on any items "
        f"and shipping we have since refunded to customers (to their original payment method or as store credit)?",
        f"Take the orders placed between {fmt_day(start)} and {fmt_day(end)} inclusive ({tzname(w)} time). For each "
        f"{region_word}, I need the sales tax customers paid us on them, net of the tax on any items and shipping we "
        f"have refunded since, whether the refund went to the original payment method or as store credit.",
    ])
    prompt = (
        f"{intro} {ask}{fee}\n\n"
        + (f"Count every sales tax on an order (GST, HST, PST and QST, and any tax on shipping) under the province the "
           f"order was shipped to; orders shipped outside Canada carry none. " if canada else
           f"Count every sales tax on an order (state, county, city and district taxes, and any tax on shipping) under the "
           f"state the order was shipped to; orders shipped outside the US carry none. ")
        + ("Count the retail delivery fees some states charge on deliveries as tax. " if fees else "")
        + f"Leave out test orders and orders we were never paid for. {TEST_DEF}{store_sentences(w)}\n\n"
        + answer_block(fields))
    return {"family": "sales_tax", "title": f"Sales tax by state for {label}", "prompt": prompt, "fields": fields,
            "tests": "Tax customers really paid, by shipping state, less tax really given back."}


# ---------------------------------------------------------------- F2 monthly close


def monthly_close(w: World, r: random.Random):
    y, m = r.choice(eligible_months(w))
    start, end = month_bounds(y, m)
    label = f"{MONTHS[m]} {y}"
    n = gross = disc = ship = ship_alt = gift = 0.0
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or not placed_in(w, o, start, end) or not paid(o):
            continue
        n += 1
        skip = {l.id for l in unpaid_lines(o)}
        for l in o.lines:
            if l.id in skip:
                continue
            if merch(l):
                gross += l.original_total
                disc += l.all_discount
            elif l.product and l.product.kind == "gift_card":
                gift += l.net
        if "shipping_basis" in IGNORE:
            ship += o.shipping_price
        else:
            ship += o.shipping_net if shipping_paid(o) else 0.0
        ship_alt += o.shipping_net
    returns = 0.0
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or not paid(o):
            continue
        for ref in money_back_refunds(o):
            if start <= local_day(w, money_back_date(ref)) <= end and refund_is_return(o, ref):
                returns += sum(rl.subtotal for rl in ref.lines if merch(rl.line))
    fields = [
        int_field("orders", n, "number of orders placed in the month that customers paid for"),
        money_field("gross_sales", gross, "products at full price before discounts, in USD to the cent"),
        money_field("discounts", disc, "discounts on those products, as a positive number in USD to the cent"),
        money_field("returns", returns, "returns booked in the month, in USD to the cent"),
        money_field("net_sales", gross - disc - returns, "gross sales less discounts less returns, in USD to the cent"),
        {**money_field("shipping", ship, "shipping charged on the month's orders after shipping discounts, in USD to the cent"),
         **({"also_accept": [cents(ship_alt)], "also_accept_reason": "shipping on an order whose checkout payment lapsed uncollected, counted as charged"} if abs(ship_alt - ship) > 0.004 else {})},
        money_field("gift_card_sales", gift, "gift cards sold on the month's orders, in USD to the cent"),
    ]
    fee = ""
    if w.cfg.return_fee:
        fee = " When we kept a return fee, count the returned products at their full value; the fee is not part of this report."
    intro = r.choice([
        f"I'm closing the books for {label} and need our sales summary.",
        f"Month-end for {label}: can you pull our sales summary?",
        f"I need the {label} sales numbers for the board pack.",
    ])
    sales_rule = r.choice([
        f"Sales are the orders placed in {label} ({tzname(w)} time) that customers paid for, as they were sold. Leave out "
        f"cancelled orders entirely, including any refunds on them, and leave out test orders.",
        f"Count the orders placed in {label} ({tzname(w)} time) that customers paid for, as they were sold; cancelled "
        f"orders and test orders don't count at all, and neither do refunds on cancelled orders.",
    ])
    prompt = (
        f"{intro}\n\n{sales_rule} {CANCELLED_DEF} {TEST_DEF}{store_sentences(w, free_goods=True)} Products means the goods we sell: "
        f"not gift cards and not package protection. Count only items customers paid for.\n\n"
        f"Returns are the products (after discounts, before tax and shipping) that we refunded because the customer sent "
        f"them back or because we never sent them, whether the money went back to the customer's original payment "
        f"method or as store credit. Count each return in the month the money or credit went back to the customer, even "
        f"if the order was placed in an earlier month. A swap for another item is not a return, and money given back "
        f"without any product coming back or going unsent is not a return. {RETURN_READING}{fee}\n\n"
        + answer_block(fields))
    return {"family": "monthly_close", "title": f"Sales summary for {label}", "prompt": prompt, "fields": fields,
            "tests": "Paid sales, products only, returns by the date money really went back."}


# ---------------------------------------------------------------- F3 shipping speed


def business_deadline(w: World, t: dt.datetime, days: int) -> dt.datetime:
    d = local_day(w, t)
    while d.weekday() >= 5:
        d += dt.timedelta(days=1)
    added = 0
    while added < days:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    end = dt.datetime(d.year, d.month, d.day, 23, 59, 59, tzinfo=w.zone)
    return end.astimezone(dt.timezone.utc)


def ship_speed(w: World, r: random.Random):
    y, m = r.choice(eligible_months(w, (2026, 6), (2026, 10)))
    start, end = month_bounds(y, m)
    label = f"{MONTHS[m]} {y}"
    days = r.choice([2, 3])
    # the cutoff is never after the day before the export, so "not sent by the cutoff" is settled by the records
    cutoff_day = min(end + dt.timedelta(days=r.choice([30, 45])), dt.date(2026, 11, 30),
                     w.local(w.export_at).date() - dt.timedelta(days=1))
    cutoff = dt.datetime(cutoff_day.year, cutoff_day.month, cutoff_day.day, 23, 59, 59, tzinfo=w.zone).astimezone(dt.timezone.utc)
    n = quick = late = 0
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or o.kind == "pos" or not o.shippable() or not placed_in(w, o, start, end) \
                or not paid(o):
            continue
        needs = {}
        for l in o.shippable():
            q = l.qty - o.refunded_qty(l)
            if q > 0:
                needs[l.id] = q
        if not needs:
            continue
        n += 1
        shipped = shipped_map(o)
        firsts = [t for l in o.shippable() for t, _ in shipped.get(l.id, [])]
        if firsts and min(firsts) <= business_deadline(w, o.processed_at, days):
            quick += 1
        for lid, q in needs.items():
            sent = sum(qq for t, qq in shipped.get(lid, []) if t <= cutoff)
            if sent < q:
                late += 1
                break
    fields = [
        int_field("orders", n, "the number of orders measured"),
        pct_field(f"first_parcel_within_{days}_business_days_pct", 100.0 * quick / n if n else 0.0,
                  "the share of those orders, as a percentage to two decimals (12.34 means 12.34%)"),
        int_field("not_fully_sent_by_cutoff", late, f"how many of those orders still had an item not yet sent by the end of {fmt_day(cutoff_day)}"),
    ]
    prompt = (
        "" + r.choice([f"How quickly did we get {label}'s orders out?", f"I want to know how fast we shipped in {label}.",
                    f"Our shipping promise is under review; how did {label} go?"]) + "\n\n"
        f"These records were exported at {export_phrase(w)}; treat that moment as now. "
        f"Measure the orders placed in {label} ({tzname(w)} time) that we ship to customers and that customers paid "
        f"for. Leave out cancelled orders, test orders, sales made in person, and orders with nothing left on them to ship. "
        f"{CANCELLED_DEF} {TEST_DEF}{store_sentences(w)} Judge "
        f"each order only by its own parcels, and only by the items still on it today (ordered, less anything refunded "
        f"or removed). An item has been sent when a carrier has taken the parcel it is in. {TAKEN_DEF} An order's first "
        f"parcel counts whatever later happened to the items in it.\n\n"
        f"1. What share of these orders had their first parcel taken by a carrier within {days} business days? Business "
        f"days are Monday to Friday, {tzname(w)} time; the day the order was placed does not count, an order placed on "
        f"a weekend is treated as placed on the next Monday, and the parcel must have been taken by the end of the "
        f"{['', 'first', 'second', 'third'][days]} business day after that.\n"
        f"2. How many of these orders still had at least one item that had not been sent by the end of "
        f"{fmt_day(cutoff_day)} ({tzname(w)} time)?\n\n" + answer_block(fields))
    return {"family": "ship_speed", "title": f"How fast {label}'s orders went out", "prompt": prompt, "fields": fields,
            "tests": "Parcels taken as the records show it (TAKEN_DEF): a label with no tracking event counts from the "
                     "label unless its goods were sent again because it never left; lines an app marked sent in a parcel "
                     "that had already left were never sent."}


# ---------------------------------------------------------------- F4 new versus returning customers


def first_paid(w: World):
    first = {}
    for o in sorted(w.orders, key=placed_at):
        if o.customer and not is_test(o) and not is_cancelled(o) and paid(o) and o.customer.id not in first:
            first[o.customer.id] = o
    return first


def kept_product_value(o: Order) -> float:
    skip = {l.id for l in unpaid_lines(o)}
    value = sum(l.net for l in o.lines if merch(l) and l.id not in skip)
    for ref in money_back_refunds(o):
        if refund_is_return(o, ref):
            value -= sum(rl.subtotal for rl in ref.lines if merch(rl.line))
    return value


def new_vs_returning(w: World, r: random.Random):
    y, m = r.choice(eligible_months(w, (2026, 6), (2026, 11)))
    start, end = month_bounds(y, m)
    label = f"{MONTHS[m]} {y}"
    first = first_paid(w)
    if "order_count" in IGNORE:  # the platform's lifetime count against the customer's orders from the month on
        column, since = {}, {}
        for o in w.orders:
            if o.customer and not o.test:
                column[o.customer.id] = column.get(o.customer.id, 0) + 1
                if local_day(w, placed_at(o)) >= start:
                    since[o.customer.id] = since.get(o.customer.id, 0) + 1
        extra = getattr(w, "count_extra", {})
    new, ret = set(), set()
    new_orders = 0
    new_rev = ret_rev = 0.0
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or not o.customer or not placed_in(w, o, start, end) or not paid(o):
            continue
        f = first[o.customer.id]
        is_new = placed_in(w, f, start, end)
        if "order_count" in IGNORE:
            cid = o.customer.id
            is_new = column.get(cid, 0) + extra.get(cid, 0) <= since.get(cid, 0)
        if is_new:
            new.add(o.customer.id)
            new_orders += 1
            new_rev += kept_product_value(o)
        else:
            ret.add(o.customer.id)
            ret_rev += kept_product_value(o)
    fee = (" When we kept a return fee, count the returned products at their full value; the fee is not part of this."
           if w.cfg.return_fee else "")
    fields = [
        int_field("new_customers", len(new), "customers whose first paid order was placed in the month"),
        int_field("returning_customers", len(ret), "customers with a paid order in the month whose first paid order was earlier"),
        int_field("new_customer_orders", new_orders, "paid orders placed in the month by new customers"),
        money_field("new_customer_product_sales", new_rev, "product sales on those orders, in USD to the cent"),
        money_field("returning_customer_product_sales", ret_rev, "product sales on returning customers' paid orders in the month, in USD to the cent"),
    ]
    prompt = (
        "" + r.choice([f"How did new and returning customers compare in {label}?",
                    f"I'd like the new-versus-returning split for {label}.",
                    f"Marketing wants to know how much of {label} came from new customers."]) + "\n\n"
        f"Use the orders placed in {label} ({tzname(w)} time) that customers paid for. Leave out cancelled orders, test "
        f"orders and orders with no customer record, in {label} and in every earlier month. {CANCELLED_DEF} {TEST_DEF}"
        f"{store_sentences(w)} A customer is new in {label} if their first-ever order with us that they "
        f"paid for (and that was not cancelled) was placed in {label}; otherwise they are returning.\n\n"
        f"Product sales are what customers paid for products (not gift cards, not package protection) after discounts, "
        f"before tax and shipping, less the products we have since refunded because they were sent back or never sent "
        f"(paid back to the original payment method or as store credit). {RETURN_READING}{fee}\n\n"
        + answer_block(fields))
    return {"family": "new_vs_returning", "title": f"New versus returning customers in {label}", "prompt": prompt,
            "fields": fields, "tests": "First paid order across the store's whole history; paid orders only."}


# ---------------------------------------------------------------- F5 welcome codes


def welcome_codes(w: World, r: random.Random):
    codes = [c for c, *_ in w.cfg.welcome_codes]
    start = dt.date(2026, r.choice([5, 6, 7]), 1)
    end = dt.date(2026, 9, 30)
    first = first_paid(w)
    by_customer = {}
    for o in sorted(w.orders, key=lambda o: o.processed_at):
        if o.customer and not is_test(o) and not is_cancelled(o) and paid(o):
            by_customer.setdefault(o.customer.id, []).append(o)
    stats = {c: {"n": 0, "basket": 0.0, "disc": 0.0, "repeat": 0} for c in codes}
    for cid, o in first.items():
        if not placed_in(w, o, start, end):
            continue
        used = [a.code for a in o.apps if a.code in codes]
        if not used:
            continue
        s = stats[used[0]]
        s["n"] += 1
        basket = [l for l in o.lines if merch(l) and (l.added == "checkout" or "addon" in IGNORE)]
        s["basket"] += sum(l.net for l in basket)
        s["disc"] += sum(l.all_discount for l in basket)
        later = [x for x in by_customer[cid] if x is not o and o.processed_at < x.processed_at <= o.processed_at + dt.timedelta(days=60)]
        if later:
            s["repeat"] += 1
    fields = []
    for c in codes:
        s = stats[c]
        key = c.lower()
        fields += [
            int_field(f"{key}_new_customers", s["n"], f"new customers whose first order used {c}"),
            money_field(f"{key}_avg_basket", s["basket"] / s["n"] if s["n"] else 0.0, "their average first-order basket, in USD to the cent"),
            money_field(f"{key}_discount_total", s["disc"], "the total discount on those first orders, in USD to the cent"),
            pct_field(f"{key}_repeat_60d_pct", 100.0 * s["repeat"] / s["n"] if s["n"] else 0.0,
                      "the share of them who placed another paid order within 60 days, as a percentage to two decimals"),
        ]
    prompt = (
        "" + r.choice([f"We run two welcome codes, {codes[0]} and {codes[1]}. Which one brings in better customers?",
                    f"I'm deciding whether to keep {codes[0]} or {codes[1]} as our welcome offer.",
                    f"Compare our two first-order codes, {codes[0]} and {codes[1]}, for me."]) + "\n\n"
        f"Look at new customers whose first order with us was placed from {fmt_day(start)} through {fmt_day(end)} "
        f"({tzname(w)} time) and used one of the two codes. A customer's first order is their first-ever order with us "
        f"that they paid for and that was not cancelled; a customer who had ordered before is not new, whatever code "
        f"they used. {CANCELLED_DEF}{store_sentences(w)}\n\n"
        f"- The basket is the products (not gift cards, not package protection) the customer chose at checkout, after "
        f"discounts, before tax and shipping, as placed.\n"
        f"- The discount total is every discount on the products in those baskets.\n"
        f"- Another paid order counts if it was placed within 60 days (1,440 hours) after the first order, was paid "
        f"for and was not cancelled.\n\nTest orders don't count anywhere. {TEST_DEF}\n\n" + answer_block(fields))
    return {"family": "welcome_codes", "title": "Which welcome code brings in better customers", "prompt": prompt,
            "fields": fields, "tests": "Checkout basket without add-ons accepted after payment; first paid order across all history."}


# ---------------------------------------------------------------- F6 refunds scorecard


def refunds_scorecard(w: World, r: random.Random):
    if r.random() < 0.5:
        start, end, label = dt.date(2026, 7, 1), dt.date(2026, 9, 30), "the third quarter of 2026"
    else:
        y, m = r.choice(eligible_months(w, (2026, 6), (2026, 9)))
        start, end = month_bounds(y, m)
        label = f"{MONTHS[m]} {y}"
    n = collected = back = credit = gift_back = 0.0
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or not placed_in(w, o, start, end) or not paid(o):
            continue
        n += 1
        collected += money_in(o)
        for ref in money_back_refunds(o):
            ok = [t for t in ref.txns if t.kind == "REFUND" and t.status == "SUCCESS"]
            tx = ok if ok else (ref.retried.txns if getattr(ref, "retried", None) else [t for t in ref.txns if t.kind == "REFUND"])
            for t in tx:
                # LENIENT (the joint reading): a refund onto the gift card the customer paid with is
                # read as refunded to the payment method rather than issued as store credit; the amounts
                # and the store-credit share move together, so build21 records it as one whole reading.
                if credit_gateway(t.gateway) and not (LENIENT and t.gateway == "gift_card"):
                    credit += t.amount
                    if t.gateway == "gift_card":
                        gift_back += t.amount
                else:
                    back += t.amount
    fields = [
        int_field("paid_orders", n, "orders placed in the period that customers paid for"),
        money_field("collected", collected, "everything customers paid on those orders, by every payment method, in USD to the cent"),
        money_field("refunded_to_payment", back, "paid back to customers' original payment methods, in USD to the cent"),
        money_field("store_credit_issued", credit, "given back as store credit, in USD to the cent"),
        pct_field("refund_rate_pct", 100.0 * (back + credit) / collected if collected else 0.0,
                  "refunds and store credit together as a share of collected, as a percentage to two decimals"),
        pct_field("store_credit_share_pct", 100.0 * credit / (back + credit) if back + credit else 0.0,
                  "store credit as a share of refunds and store credit together, as a percentage to two decimals"),
    ]
    prompt = (
        "" + r.choice([f"I need our refund scorecard for the orders placed in {label} ({tzname(w)} time), as things stand today.",
                    f"How much did we give back on the orders placed in {label} ({tzname(w)} time)? Use the records as they stand today.",
                    f"Pull the refund numbers for {label}'s orders ({tzname(w)} time), as of today."]) + "\n\n"
        f"Use the orders customers paid for, and leave out cancelled orders and test orders. {CANCELLED_DEF} {TEST_DEF} "
        f"Collected is the money customers actually "
        f"paid us on these orders, with gift cards and store credit counted as payment. Count only money and credit "
        f"that actually reached the customer."
        + (" Shop Cash that customers spend with us is paid to us by Shop: count it as payment, and Shop Cash put back "
           "on a refund as money paid back to the original payment method." if takes_shop_cash(w) else "")
        + (" Orders our retail partners send us through their ordering app are paid on invoice: count them as paid and "
           "their full totals as collected, although no payment is recorded on them."
           if any(o.truth.get("invoiced") for o in w.orders) else "")
        + (" An order counts as paid if the customer paid anything for it, even if only its shipping."
           if any(o.truth.get("gift_paid_ship") for o in w.orders) else "")
        + "\n\n" + answer_block(fields))
    return {"family": "refunds_scorecard", "title": f"Refund scorecard for {label}", "prompt": prompt, "fields": fields,
            "tests": "Money really collected and really paid back; hand-typed payments and failed refunds."}


# ---------------------------------------------------------------- F7 card approvals


def card_approvals(w: World, r: random.Random):
    if w.cfg.capture != "manual":
        return None
    since = dt.date(2026, r.choice([6, 7, 8]), 1)
    awaiting = amount = lost_n = lost_amt = 0
    for o in w.orders:
        if is_test(o) or is_cancelled(o):
            continue
        auths = [t for t in o.ok_txns(("AUTHORIZATION",)) if t.gateway != "shop_cash"]
        if not auths:
            continue
        fresh = [a for a in o.open_auths() if w.export_at - a.created_at < dt.timedelta(days=7)]
        if "approval_status" in IGNORE:
            fresh = o.open_auths() if o.financial_status == "AUTHORIZED" else []
        if fresh:
            awaiting += 1
            amount += sum(a.amount for a in fresh)
        if local_day(w, o.processed_at) >= since:
            lapsed = any(t.kind == "CAPTURE" and t.status == "FAILURE" for t in o.txns) or any(
                w.export_at - a.created_at >= dt.timedelta(days=7) for a in o.open_auths())
            if "approval_status" in IGNORE:
                lapsed = o.financial_status == "EXPIRED"
            if lapsed and money_in(o) == 0:
                lost_n += 1
                lost_amt += o.total_price
    fields = [
        int_field("orders_awaiting_capture", awaiting, "orders with a card approval we can still capture today"),
        money_field("amount_capturable", amount, "the total we can still capture on them, in USD to the cent"),
        int_field("orders_lost", lost_n, f"orders placed since {fmt_day(since)} on which a card approval lapsed and no money was ever collected"),
        money_field("amount_lost", lost_amt, "the order totals of those orders, in USD to the cent"),
    ]
    prompt = (
        f"These records were exported at {export_phrase(w)}; treat that moment as now. We approve customers' "
        f"cards at checkout and capture the payment when the order "
        f"ships. A card approval can be captured for 7 days after it was given; after that it lapses, whether or not we "
        f"tried to capture it.\n\n"
        f"1. How many orders have a card approval that has not lapsed as of now, and how much can we capture on them?\n"
        f"2. Of the orders placed since {fmt_day(since)} ({tzname(w)} time), on how many did a card approval lapse "
        f"without our ever collecting any money on the order by any means, and what do those orders' totals add up "
        f"to (each order's total including anything later added to it, before any refunds)?\n\n"
        f"Leave out cancelled orders and test orders. {CANCELLED_DEF} {TEST_DEF}\n\n" + answer_block(fields))
    return {"family": "card_approvals", "title": "Card approvals we can still collect", "prompt": prompt,
            "fields": fields, "tests": "Lapsed approvals; payments typed by hand after a refused capture are not money."}


# ---------------------------------------------------------------- F8 sale review by product type


def sale_review(w: World, r: random.Random):
    windows = [s for s in w.cfg.sale_windows if s[0].year == 2026]
    s0, s1, pct, title = r.choice(windows)
    units, revenue = {}, {}
    for o in w.orders:
        if is_test(o) or is_cancelled(o) or not placed_in(w, o, s0, s1) or not paid(o):
            continue
        skip = {l.id for l in unpaid_lines(o)}
        groups = set()
        for l in o.lines:
            if l.id in skip or not merch(l):
                continue
            if l.group_id and "set_pieces" not in IGNORE:
                key = (l.group_title, l.product_type)
                if l.group_id not in groups:
                    groups.add(l.group_id)
                    units[l.product_type] = units.get(l.product_type, 0) + l.group_qty
            else:
                units[l.product_type] = units.get(l.product_type, 0) + l.qty
            revenue[l.product_type] = revenue.get(l.product_type, 0.0) + l.net
    types = sorted(units, key=lambda t: (-revenue.get(t, 0), t))
    fields = []

    def key_of(t):  # products with no product type are reported together
        return "".join(ch if ch.isalnum() else "_" for ch in t.lower()).strip("_") or "no_product_type"

    def name_of(t):
        return t or "products with no product type"
    for t in types:
        fields.append(int_field(f"units_{key_of(t)}", units[t], f"units of {name_of(t)}"))
    for t in types:
        fields.append(money_field(f"sales_{key_of(t)}", revenue[t], f"product sales of {name_of(t)}, in USD to the cent"))
    prompt = (
        "" + r.choice(["", "Quick one for the sale debrief. ", "Merchandising wants the sale numbers. "]) +
        f"Our {title} ran from {fmt_day(s0)} through {fmt_day(s1)} ({tzname(w)} time). For the orders placed during the "
        f"sale that customers paid for, how many units of each product type did we sell, and what were the product "
        f"sales of each type?\n\n"
        f"Count products as sold (before any returns), and only items customers paid for; leave out cancelled orders, "
        f"test orders, gift cards and package protection. {CANCELLED_DEF} {TEST_DEF}{store_sentences(w, free_goods=True)} "
        f"A set sold as one product counts as one unit of its own product type. "
        f"Product sales are after discounts, before tax and shipping.\n\n" + answer_block(fields))
    return {"family": "sale_review", "title": f"{title} review by product type", "prompt": prompt, "fields": fields,
            "tests": "Sets recorded as component pieces; unpaid add-ons; replacements typed in by hand."}


# The benchmark's tracks: each family belongs to one.
TRACKS = {
    "sales_tax": "finance", "monthly_close": "finance", "refunds_scorecard": "finance", "card_approvals": "finance",
    "ship_speed": "operations", "sale_review": "operations",
    "new_vs_returning": "customers", "welcome_codes": "customers",
    "support_a": "support", "support_b": "support",
}
TRACK_NAMES = {"finance": "Finance", "operations": "Operations", "customers": "Customers and growth",
               "support": "Support", "checkout": "Checkout"}

FAMILIES = [sales_tax, monthly_close, ship_speed, new_vs_returning, welcome_codes, refunds_scorecard, card_approvals,
            sale_review]

from support import support_a, support_b  # noqa: E402  (appended so earlier families keep their seeds)

FAMILIES += [support_a, support_b]

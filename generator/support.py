"""Support track: a queue of five customer tickets, each answered from the store's records under stated policies.
Every ticket is grounded in the world's truth, and most hide a record mechanism.
"""

from __future__ import annotations

import datetime as dt
import random

from families import (TAKEN_DEF, answer_block, export_phrase, fmt_day, int_field, is_cancelled, is_test, local_day,
                      money_field, recorded_scan, takes_shop_cash, taken_time, tzname)
from texts import ticket_text
from world import CREDIT_GATEWAYS, EXPORT_AT, Order, World, cents



def str_field(name, truth, doc):
    return {"name": name, "type": "string", "truth": truth, "doc": doc}


def recent(w: World, o: Order) -> bool:
    return dt.date(2026, 8, 15) <= local_day(w, o.processed_at) <= dt.date(2026, 11, 24)


NOT_CARD = ("gift_card", "bogus", "shop_cash", "shopify_store_credit")


def card_charges(o: Order):
    """Charges that went through to the customer's card, PayPal or other checkout payment method (not a gift card,
    store credit or Shop Cash)."""
    return [t for t in o.ok_txns(("SALE", "CAPTURE")) if (t.real_money or t.after_expiry) and t.gateway not in NOT_CARD]


def scans_reported(o: Order) -> bool:
    """Every parcel of the order went by a carrier that reports scans (otherwise the records cannot show whether or
    when a carrier took it)."""
    return all(f.feed for f in o.fulfillments)


def delivered_lines(o: Order):
    """line -> local delivery day of the parcel that really carried it."""
    out = {}
    for f in o.fulfillments:
        if f.status == "SUCCESS" and f.really_shipped and f.delivered_at and f.delivered_at <= o.export_at:
            for l, _ in f.lines:
                out[l.id] = f.delivered_at
    return out


def money_paid(o: Order) -> float:
    """What the customer really paid on the order, by any method (gift cards included)."""
    return cents(sum(t.amount for t in o.ok_txns(("SALE", "CAPTURE"))
                     if (t.real_money or t.after_expiry) and t.gateway != "bogus"))


def given_back(o: Order) -> float:
    """Money and store credit that really reached the customer, retries included."""
    return cents(sum(t.amount for t in o.ok_txns(("REFUND",))))


# ---------------------------------------------------------------- the customer's own words (texts.ticket_text)


def _ticket_index(w: World) -> dict:
    """How many orders share a placed-on day with an item, or with a total: a ticket may name the order by those
    only where they pick out one order."""
    idx = w.__dict__.get("_ticket_index")
    if idx is None:
        items, totals = {}, {}
        for o in w.orders:
            if o.test:
                continue
            day = local_day(w, o.processed_at)
            for title in {l.title for l in o.lines}:
                items[(day, title)] = items.get((day, title), 0) + 1
            key = (day, cents(o.total_price))
            totals[key] = totals.get(key, 0) + 1
        idx = w.__dict__["_ticket_index"] = {"items": items, "totals": totals}
    return idx


def customer_text(w: World, kind: str, o: Order, r: random.Random, item=None) -> str:
    """A customer's message about order o. It always identifies o: by its number, or by the day it was placed with an
    item or the amount, and the day is offered only where that combination matches no other order. When the ticket is
    about one item, the message names it."""
    idx = _ticket_index(w)
    day = local_day(w, o.processed_at)
    details = {"order_name": o.name, "vertical": w.cfg.vertical, "country": w.cfg.country,
               "currency": w.cfg.currency}
    line = item or next((l for l in o.lines if l.product and l.product.kind == "regular"), None)
    label = None
    if line is not None:
        label = line.title
        if item is not None and sum(1 for l in o.lines if l.title == line.title) > 1 and line.variant_title:
            label = f"{line.title} ({line.variant_title})"  # the same product twice: the size says which
        details["item_title"] = label
    by_item = line is not None and idx["items"].get((day, line.title), 0) == 1
    by_total = kind != "charged_twice" and o.total_price > 0 and idx["totals"].get((day, cents(o.total_price)), 0) == 1
    if by_total:
        details["amount"] = o.total_price
    if (line is None or by_item) and (by_total or "amount" not in details):
        details["placed_on"] = day
    for _ in range(12):
        msg = ticket_text(kind, r, details)
        if item is None or label in msg:
            return msg
    return f"{msg} ({label})"


# ---------------------------------------------------------------- ticket kinds; each returns (message, fields) or None


def t_vip(w, customer, orders, k, threshold):
    start = w.export_at - dt.timedelta(days=365)
    spend = 0.0
    for o in orders:
        if o.test or o.processed_at < start:
            continue
        spend += money_paid(o) - given_back(o)
    spend = cents(spend)
    msg = (f"Customer {customer.id} writes: \"Do I qualify for VIP yet? I feel like I've spent a lot with you this "
           f"year.\"")
    return msg, [
        money_field(f"t{k}_net_spend_12m", spend, "what this customer paid us on orders placed in the 365 days (8,760 hours) before now, by any payment method (gift cards included), less the money and store credit we have given back to them on those orders, in USD"),
        str_field(f"t{k}_qualifies_for_vip", "yes" if spend >= threshold else "no", f'"yes" if that is ${threshold:,.0f} or more, otherwise "no"'),
    ]


def t_customer_refunds(w, customer, orders, k):
    since = w.export_at - dt.timedelta(days=60)
    back = credit = owed = gift = 0.0
    for o in orders:
        for r in o.refunds:
            if r.kind in ("exchange", "removal"):  # no money moves on these; a cancellation's refund reaches them
                continue
            for t in r.txns:
                if t.kind == "REFUND" and t.status == "SUCCESS" and t.created_at >= since:
                    if t.gateway in CREDIT_GATEWAYS:
                        credit += t.amount
                        gift += t.amount if t.gateway == "gift_card" else 0.0
                    else:
                        back += t.amount
            failed = [t for t in r.txns if t.kind == "REFUND" and t.status == "FAILURE"]
            if failed and not getattr(r, "retried", None):
                owed += sum(t.amount for t in failed)
    msg = (f"Customer {customer.id} writes: \"I've sent a few things back recently. What have you actually refunded me, "
           f"and is anything still on its way?\"")
    return msg, [
        gift_alt(money_field(f"t{k}_paid_back_last_60_days", back, "money that reached this customer's original payment methods in the last 60 days (since 1,440 hours before now), across all their orders, in USD"), back + gift),
        gift_alt(money_field(f"t{k}_store_credit_last_60_days", credit, "store credit issued to them in the same period, in USD"), credit - gift),
        money_field(f"t{k}_still_owed", owed, "refund money we promised them on any order that never reached them, in USD"),
    ]


def taken_by_export(f, at) -> bool:
    """A carrier took the parcel by the export, as TAKEN_DEF reads the records (build 3: a parcel with no tracking
    event counts from its label unless its items were sent again because it never left)."""
    t = taken_time(f)
    return t is not None and t <= at


def one_parcel(o: Order) -> bool:
    """The order went in one parcel (one label, perhaps recorded as two fulfillments)."""
    labels = {tuple(f.tracking_ids) or (f.id,) for f in o.fulfillments if f.status == "SUCCESS"}
    return len(labels) == 1


def resends(w: World, o: Order):
    """Later orders through which the store re-sent this order's items free of charge (a replacement or a reship),
    whatever the reason (a label never scanned, a parcel lost, damaged or wrong), as of the export."""
    return [x for x in w.orders if x.replacement_of is o and x.created_at <= o.export_at]


def t_not_arrived(w, o, k, tr):
    took = "yes" if any(taken_by_export(f, o.export_at) for f in o.fulfillments) else "no"
    sent = resends(w, o)
    resent = sent[0].name if sent else "none"
    example = o.name_fmt.format(n=1234)
    msg = customer_text(w, "where_is_order", o, tr)
    return msg, [
        str_field(f"t{k}_carrier_took_parcel", took, '"yes" if a carrier ever took the parcel for this order, otherwise "no"'),
        str_field(f"t{k}_already_sent_again", resent,
                  f'the order number of any later order through which we already re-sent this order\'s items free of '
                  f'charge, as a replacement or reship (for example "{example}"), or "none"; a later order the '
                  f'customer paid for, such as a subscription renewal, is not a re-send'),
    ]


def gift_alt(field, value):
    return {**field, "also_accept": [cents(value)]} if abs(cents(value) - field["truth"]) > 0.004 else field


def t_refund_status(w, o, k, tr):
    back = credit = owed = gift = 0.0
    for r in o.refunds:
        if r.kind in ("exchange", "removal"):
            continue
        ok = [t for t in r.txns if t.kind == "REFUND" and t.status == "SUCCESS"]
        for t in ok:
            if t.gateway in CREDIT_GATEWAYS:
                credit += t.amount
                gift += t.amount if t.gateway == "gift_card" else 0.0
            else:
                back += t.amount
        failed = [t for t in r.txns if t.kind == "REFUND" and t.status == "FAILURE"]
        if failed and not getattr(r, "retried", None):
            owed += sum(t.amount for t in failed)
    msg = customer_text(w, "refund_not_received", o, tr)
    return msg, [
        gift_alt(money_field(f"t{k}_paid_back_to_payment", back, "money we have actually paid back to the customer's original payment method on this order, in USD"), back + gift),
        gift_alt(money_field(f"t{k}_store_credit_issued", credit, "store credit we have actually issued on this order, in USD"), credit - gift),
        money_field(f"t{k}_still_owed", owed, "refund money we promised but that never reached the customer, in USD"),
    ]


def t_missing_item(w, o, k, line, tr):
    shipped = any(taken_by_export(f, o.export_at) and any(l is line for l, _ in f.lines) for f in o.fulfillments)
    already = sum(r.amount for r in o.refunds if r.kind == "never_shipped" and any(rl.line is line for rl in r.lines))
    due = 0.0 if shipped or already else cents(line.net + line.tax)
    msg = customer_text(w, "missing_item", o, tr, item=line)
    return msg, [
        str_field(f"t{k}_item_left_warehouse", "yes" if shipped else "no", '"yes" if that item ever left our warehouse with a carrier, otherwise "no"'),
        money_field(f"t{k}_already_refunded", already, "what we have already refunded for that item, in USD"),
        money_field(f"t{k}_refund_due_now", due, "what we should refund now under our policy, in USD"),
    ]


def t_double_charge(w, o, k, tr):
    charges = card_charges(o)
    extra = "none"
    for l in o.lines:  # an item added after checkout and charged on its own, whenever that charge went through
        if l.added in ("post_purchase", "edit") and l.added_at and any(
                dt.timedelta(0) <= c.created_at - l.added_at <= dt.timedelta(minutes=10) for c in charges):
            extra = l.title
            break
    msg = customer_text(w, "charged_twice", o, tr)
    return msg, [
        int_field(f"t{k}_successful_charges", len(charges), "how many charges on this order actually went through to the customer's card, PayPal or other checkout payment method (not a gift card, store credit or Shop Cash)"),
        money_field(f"t{k}_total_charged", sum(t.amount for t in charges), "their total, in USD"),
        str_field(f"t{k}_other_charge_was_for", extra, 'if more than one charge on this order went through, the product title the other charge paid for (whenever it went through), or "none"'),
    ]


def t_return(w, o, k, line, fee):
    dl = delivered_lines(o)
    left = line.qty - o.refunded_qty(line)
    can = line.id in dl and left > 0 and (local_day(w, w.export_at) - local_day(w, dl[line.id])).days <= 30
    unit_net, unit_tax = cents(line.net / line.qty), cents(line.tax / line.qty)
    card = cents(unit_net + unit_tax - fee) if can else 0.0
    credit = cents(unit_net + unit_tax) if can else 0.0
    size = "" if not line.variant_title or line.variant_title in ("Default Title", "Default") else f" ({line.variant_title})"
    msg = f"Can I still return one {line.title}{size} from order {o.name}? How much would I get back?"
    return msg, [
        str_field(f"t{k}_can_return", "yes" if can else "no", '"yes" if one of these can still be returned today under our policy, otherwise "no"'),
        money_field(f"t{k}_refund_to_payment", card, "what we would pay back to the original payment for one unit, or 0, in USD"),
        money_field(f"t{k}_store_credit_option", credit, "the store credit we would give instead for one unit, or 0, in USD"),
    ]


def support_queue(w: World, r: random.Random, which: str):
    pool = [o for o in w.orders if recent(w, o) and not is_test(o) and not is_cancelled(o) and o.customer
            and o.kind in ("web", "subscription")]
    tracked = [o for o in pool if scans_reported(o)]  # tickets about parcels need a carrier that reports scans
    used = set()

    def pick(cands):
        cands = [o for o in cands if o.id not in used]
        if not cands:
            return None
        o = r.choice(cands)
        used.add(o.id)
        return o

    tickets = []
    # 1. never arrived: often a one-parcel order whose label has no tracking event, either never collected (its items
    # were sent again) or taken all the same (no event reached us, and nothing was sent again); otherwise a parcel the
    # carrier reported. An order the customer already exchanged was plainly received, and is not asked about.
    exchanged = {x.exchange_of.id for x in w.orders if x.exchange_of is not None}
    tracked_ok = [o for o in tracked if o.id not in exchanged]
    never = [o for o in tracked_ok if o.truth.get("never_scanned") and one_parcel(o)]
    silent = [o for o in pool if o.id not in exchanged and one_parcel(o) and not resends(w, o)
              and all(f.really_shipped and recorded_scan(f) is None and taken_by_export(f, o.export_at)
                      for f in o.fulfillments if f.status == "SUCCESS")]
    reported = [o for o in tracked_ok if o.fulfillments and all(f.really_shipped for f in o.fulfillments)]
    x = r.random()
    o = pick(never if never and x < 0.4 else silent if silent and x < 0.7 else reported)
    if o:
        tickets.append(lambda k, o=o, tr=random.Random(r.getrandbits(32)): t_not_arrived(w, o, k, tr))
    # 2. refund status: favour failed refunds and store credit
    refunded = [o for o in pool if any(x.kind in ("return", "never_shipped") for x in o.refunds)]
    tricky = [o for o in refunded if o.truth.get("failed_refunds") or any(t.gateway == "shopify_store_credit" for t in o.txns)]
    o = pick(tricky if tricky and r.random() < 0.75 else refunded)
    if o:
        tickets.append(lambda k, o=o, tr=random.Random(r.getrandbits(32)): t_refund_status(w, o, k, tr))
    # 3. missing item: a line an app marked as sent, or a backordered line that really shipped later
    def refunded_otherwise(o, l):
        return any(rl.line is l for r in o.refunds if r.kind != "never_shipped" for rl in r.lines)

    def readable(o, l):
        """The records show which parcel the item was in without line-level tables: the customer's box (the first
        parcel) and one later fulfillment, which can only be the item's; no refund but one for that item."""
        ok = [f for f in o.fulfillments if f.status == "SUCCESS"]
        return len(ok) == 2 and all(r.kind == "never_shipped" and all(rl.line is l for rl in r.lines)
                                    for r in o.refunds)

    false_f = [(o, l) for o in tracked for l in (o.truth.get("false_fulfilled") or []) if not refunded_otherwise(o, l)
               and readable(o, l)]
    real_b = [(o, l) for o in tracked for l in (o.truth.get("backorder") or []) if not o.truth.get("false_fulfilled")
              and not refunded_otherwise(o, l) and readable(o, l)
              and any(f.really_shipped for f in o.fulfillments if any(x is l for x, _ in f.lines))]
    cands = false_f if false_f and r.random() < 0.7 else real_b
    cands = [(o, l) for o, l in cands if o.id not in used]
    if cands:
        o, l = r.choice(cands)
        used.add(o.id)
        tickets.append(lambda k, o=o, l=l, tr=random.Random(r.getrandbits(32)): t_missing_item(w, o, k, l, tr))
    # 4. charged twice
    pp = [o for o in pool if o.truth.get("post_purchase") is not None]
    retry = [o for o in pool if any(t.status == "FAILURE" and t.kind in ("SALE", "AUTHORIZATION") for t in o.txns)]
    o = pick(pp if pp and r.random() < 0.65 else (retry or pp))
    if o:
        tickets.append(lambda k, o=o, tr=random.Random(r.getrandbits(32)): t_double_charge(w, o, k, tr))
    # 5. return window: lines near the 30-day edge, split parcels and discounted lines
    fee = w.cfg.return_fee if w.cfg.returns_portal else 0.0
    lines = []
    for o in tracked:
        dl = delivered_lines(o)
        # the records give the item's delivery day only when every parcel of the order was delivered the same day,
        # and its refunded quantity only when no refund took any item off the order
        days = {local_day(w, f.delivered_at) if f.delivered_at else None for f in o.fulfillments if f.status == "SUCCESS"}
        if len(days) != 1 or None in days or any(r.lines for r in o.refunds):
            continue
        for l in o.lines:
            if l.id in dl and l.product and l.product.kind == "regular" and not l.group_id:
                age = (local_day(w, w.export_at) - local_day(w, dl[l.id])).days
                if 20 <= age <= 40:
                    lines.append((o, l))
    lines = [(o, l) for o, l in lines if o.id not in used]
    if lines:
        o, l = r.choice(lines)
        used.add(o.id)
        tickets.append(lambda k, o=o, l=l: t_return(w, o, k, l, fee))
    # 6. a customer-level ticket: VIP status or refunds across all their orders
    by_customer = {}
    for o in w.orders:
        if o.customer and not is_test(o):
            by_customer.setdefault(o.customer.id, []).append(o)
    rich = [cid for cid, os_ in by_customer.items() if len(os_) >= 3 and cid not in {o.customer.id for o in w.orders if o.id in used}]
    tricky = [cid for cid in rich if any(o.kind in ("replacement", "exchange", "imported") or o.truth.get("failed_refunds")
                                         or any(x.gateway == "shopify_store_credit" for x in o.txns) for o in by_customer[cid])]
    if tricky or rich:
        cid = r.choice(tricky if tricky and r.random() < 0.8 else rich)
        orders = by_customer[cid]
        customer = orders[0].customer
        if r.random() < 0.5:
            start = w.export_at - dt.timedelta(days=365)
            spend = sum(money_paid(o) - given_back(o) for o in orders if o.processed_at >= start)
            threshold = float(max(100, round(spend / 50) * 50 + r.choice([-50, 0, 50])))
            tickets.append(lambda k, c=customer, os_=orders, th=threshold: t_vip(w, c, os_, k, th))
        else:
            tickets.append(lambda k, c=customer, os_=orders: t_customer_refunds(w, c, os_, k))
    r.shuffle(tickets)
    if len(tickets) < 5:
        return None
    body, fields = [], []
    for k, make in enumerate(tickets, 1):
        msg, fs = make(k)
        body.append(f"Ticket {k}: {msg}" if msg.startswith("Customer ") else f"Ticket {k}: \"{msg}\"")
        fields += fs
    fee_text = (f"to the original payment less a ${fee:.2f} return fee, or as store credit at full value"
                if fee else "to the original payment, or as store credit, at full value")
    prompt = (
        f"You're clearing this morning's support queue. These records were exported at {export_phrase(w)}; "
        f"treat that moment as now. Look each "
        f"customer's order up in the store's records and answer the questions for each ticket.\n\n"
        f"Our policies:\n"
        f"- A parcel has left our warehouse with a carrier once a carrier has taken it. {TAKEN_DEF}\n"
        f"- A missing item is refunded (its price after discounts, plus its tax) only if our records show it never left "
        f"our warehouse with a carrier; if it did leave, we open a claim with the carrier instead, and refund nothing now.\n"
        f"- An item can be returned up to and including the 30th day after the day it was delivered (the delivery day "
        f"is day 0, in our time zone), {fee_text}. Full value is the price the customer paid for the item after discounts, plus its tax.\n"
        + ("- Shop Cash that customers spend with us counts as a payment, and Shop Cash put back on a refund counts as "
           "money paid back to the original payment method, not as store credit.\n" if takes_shop_cash(w) else "")
        + "\n" + "\n".join(body) + "\n\n" + answer_block(fields))
    return {"family": f"support_{which}", "title": f"Support queue {which.upper()}", "prompt": prompt, "fields": fields,
            "tests": "Tickets answered from what really happened: parcels never taken, failed refunds, lines marked sent, add-on charges, delivery dates per parcel."}


def support_a(w, r):
    return support_queue(w, r, "a")


def support_b(w, r):
    return support_queue(w, r, "b")

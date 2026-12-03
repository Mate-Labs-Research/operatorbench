"""Write a world's records as the CSV pack a model sees, in the same layout as the real-store packs."""

from __future__ import annotations

import csv
import datetime as dt
import pathlib
import sys

from datadict import ABOUT, DICTIONARY  # noqa: E402  (the data dictionary in every pack's README.md)

from texts import fill_ref  # noqa: E402
from world import EXPORT_AT, Order, World  # noqa: E402

# The tables and columns of a real store's export (datadict.DICTIONARY), with their documentation. No refund or
# fulfillment line table, no line-item groups, no tracking ids, no refund shipping columns: a refund shows its amount
# and note, a fulfillment its carrier, statuses and times, as real records do. Three line-item columns are optional,
# as in real packs (line name, inventory, product tags); each store's surface says which it carries.
DOCS = {name: dict(cols) for name, cols in DICTIONARY.items()}
TABLES = ["orders", "line_items", "line_discount_allocations", "line_tax_lines", "discount_applications",
          "shipping_lines", "order_tax_lines", "fulfillments", "refunds", "transactions"]
OPTIONAL = {"line_items": {"name": "col_line_name", "variant_inventory_quantity": "col_inventory",
                           "product_tags": "col_product_tags"}}


def iso(t):
    if t is None:
        return ""
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def money(x):
    return f"{x:.2f}"


def text(value):
    """A note or tag as exported: a (template, other order) pair names the other order by its final number
    ({name} -> '#1234', {num} -> '1234'); a list holds several notes staff left one after another."""
    if isinstance(value, list):
        return "\n".join(t for t in (text(v) for v in value) if t)
    if isinstance(value, tuple):
        template, other = value
        return fill_ref(template, other.name) or ""
    return value or ""


def visible(o: Order, t):
    return t is not None and t <= o.export_at


def order_rows(world: World):
    rows = {name: [] for name in TABLES}
    counts = {}
    for o in world.orders:
        if o.customer:
            counts[o.customer.id] = counts.get(o.customer.id, 0) + (0 if o.test else 1)
    for o in world.orders:
        status = o.financial_status
        gateways = []
        for t in o.txns:
            if t.status == "SUCCESS" and t.kind in ("SALE", "AUTHORIZATION", "CAPTURE") and t.gateway not in gateways:
                gateways.append(t.gateway)
        codes = [a.code for a in o.apps if a.code]
        closed = None
        archive = getattr(getattr(world, "surface", None), "auto_archive", True)  # stores that archive finished orders
        if archive and o.fulfillment_status == "FULFILLED" and status in ("PAID", "REFUNDED", "PARTIALLY_REFUNDED") \
                and not o.cancelled_at:
            last = max(o.events())
            closed = last + dt.timedelta(hours=2) if last + dt.timedelta(hours=2) <= o.export_at else None
        if o.cancelled_at:
            closed = o.cancelled_at
        rows["orders"].append({
            "order_id": o.id, "name": o.name, "number": o.number, "created_at": iso(o.created_at),
            "processed_at": iso(o.processed_at), "updated_at": iso(max(o.events())), "closed_at": iso(closed),
            "cancelled_at": iso(o.cancelled_at), "cancel_reason": o.cancel_reason or "", "test": str(o.test).lower(),
            "confirmed": "true", "source_name": o.source, "tags": " | ".join(text(t) for t in o.tags),
            "note": text(o.note), "currency_code": world.cfg.currency,
            "presentment_currency_code": o.presentment_currency or world.cfg.currency, "amounts_currency_code": world.cfg.currency,
            "financial_status": status, "fulfillment_status": o.fulfillment_status,
            "return_status": o.return_status, "taxes_included": "false",
            "tax_exempt": str(o.tax_exempt).lower(), "duties_included": "false", "estimated_taxes": "false",
            "fully_paid": str(o.received >= o.total_price - 0.005 or o.status_paid).lower(),
            "refundable": str(o.net_payment > 0).lower(),
            "requires_shipping": str(bool(o.shippable())).lower(), "restockable": "true",
            "fulfillable": str(o.fulfillment_status != "FULFILLED" and not o.cancelled_at).lower(),
            "edited": str(o.edited).lower(), "has_po_number": str(o.has_po).lower(),
            "payment_gateways": " | ".join(gateways), "discount_codes": " | ".join(codes),
            "discount_code": codes[0] if codes else "",
            "customer_id": o.customer.id if o.customer else "",
            "customer_number_of_orders": counts.get(o.customer.id, 0) + getattr(world, "count_extra", {}).get(o.customer.id, 0) if o.customer else "",
            "billing_province_code": o.bill_state or "", "billing_country_code": o.ship_country if (o.bill_state or o.ship_country != world.cfg.country) else "",
            "shipping_province_code": o.ship_state or "", "shipping_country_code": o.ship_country if (o.ship_state or o.ship_country != world.cfg.country) and o.kind != "pos" else "",
            "subtotal_price": money(o.subtotal()), "total_price": money(o.total_price),
            "total_discounts": money(o.total_discounts), "total_tax": money(o.tax_total()),
            "total_shipping_price": money(o.shipping_price), "cart_discount_amount": money(o.cart_discount),
            "original_total_price": money(o.original_total_price), "net_payment": money(o.net_payment),
            "total_refunded": money(o.refunded), "total_tip_received": "0.00",
            "current_subtotal_price": money(o.current_subtotal), "current_total_price": money(o.current_total),
            "current_total_discounts": money(o.current_discounts), "current_total_tax": money(o.current_tax),
            "current_shipping_price": money(o.current_shipping),
            "current_cart_discount_amount": money(o.current_cart_discount),
        })
        inventory = getattr(world, "inventory", {})
        for l in o.lines:
            plain = not l.variant_title or l.variant_title in ("Default Title", "Default")
            stock = inventory.get(l.variant_id)
            rows["line_items"].append({
                "order_id": o.id, "line_id": l.id, "title": l.title,
                "name": l.title if plain else f"{l.title} - {l.variant_title}",
                "variant_title": l.variant_title, "sku": l.sku, "quantity": l.qty, "vendor": l.vendor,
                "product_type": l.product_type, "product_id": l.product.id if l.product else "",
                "variant_id": l.variant_id or "", "requires_shipping": str(l.requires_shipping).lower(),
                "taxable": str(l.taxable).lower(), "selling_plan_name": l.selling_plan or "",
                "original_unit_price": money(l.unit), "discounted_unit_price": money(l.discounted_total / l.qty),
                "original_total": money(l.original_total), "discounted_total": money(l.discounted_total),
                "variant_price": money(l.product.variants[0][3] if l.product else l.unit),
                "variant_compare_at_price": money(l.compare_at) if l.compare_at else "",
                "variant_inventory_quantity": "" if stock is None else stock,
                "product_tags": l.product.tags if l.product else "",
            })
            for index, amount in l.line_alloc + l.order_alloc:
                rows["line_discount_allocations"].append({"order_id": o.id, "line_id": l.id,
                                                          "discount_application_index": index, "amount": money(amount)})
            for tl in l.tax_lines:
                rows["line_tax_lines"].append({"order_id": o.id, "line_id": l.id, "title": tl.title, "rate": tl.rate,
                                               "amount": money(tl.amount)})
        for a in o.apps:
            rows["discount_applications"].append({
                "order_id": o.id, "index": a.index, "allocation_method": a.allocation_method,
                "target_selection": a.target_selection, "target_type": a.target_type, "code": a.code or "",
                "title": a.title or "", "value_amount": money(a.value_amount) if a.value_amount is not None else "",
                "value_percentage": a.value_percentage if a.value_percentage is not None else "",
            })
        if o.shipping_title:
            rows["shipping_lines"].append({
                "order_id": o.id, "shipping_line_id": f"S{o.id[1:]}", "title": o.shipping_title, "code": o.shipping_code,
                "source": "shopify", "carrier_identifier": "", "original_price": money(o.shipping_price),
                "discounted_price": money(o.shipping_net),
            })
        agg = {}
        for tl in [t for l in o.lines for t in l.tax_lines] + o.shipping_tax_lines:
            key = (tl.title, tl.rate)
            agg[key] = agg.get(key, 0.0) + tl.amount
        for (title, rate), amount in agg.items():
            rows["order_tax_lines"].append({"order_id": o.id, "title": title, "rate": rate, "amount": money(amount)})
        for f in o.fulfillments:
            if f.created_at > o.export_at:
                continue
            rows["fulfillments"].append({
                "order_id": o.id, "fulfillment_id": f.id, "status": f.status, "display_status": f.display_status,
                "created_at": iso(f.created_at), "updated_at": iso(f.updated_at or f.created_at),
                "in_transit_at": iso(f.in_transit_at) if visible(o, f.in_transit_at) else "",
                "delivered_at": iso(f.delivered_at) if visible(o, f.delivered_at) else "",
                "estimated_delivery_at": iso(f.estimated_at), "tracking_company": f.company or "",
                "tracking_number_count": len(f.tracking_ids),
            })
        for r in o.refunds:
            rows["refunds"].append({
                "order_id": o.id, "refund_id": r.id, "created_at": iso(r.created_at), "note": r.note or "",
                "amount": money(r.shown_amount if r.shown_amount is not None else r.amount),
            })
        for t in sorted(o.txns, key=lambda t: t.created_at):
            rows["transactions"].append({
                "order_id": o.id, "transaction_id": t.id, "kind": t.kind, "status": t.status, "gateway": t.gateway,
                "error_code": t.error_code or "", "created_at": iso(t.created_at), "processed_at": iso(t.processed_at),
                "amount": money(t.amount), "parent_transaction_id": t.parent.id if t.parent else "",
            })
    return rows


def write_pack(world: World, out_dir: pathlib.Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = order_rows(world)
    when = world.export_at.astimezone(dt.timezone.utc)
    about = ABOUT.format(export_date=f"{when.day} {when:%B %Y}", extra="").strip()
    readme = [about, ""]
    counts = {}
    surface = getattr(world, "surface", None)
    for name in TABLES:
        columns = list(DOCS[name])
        if name == "orders":
            columns = [c for c in columns if c not in ("confirmed", "estimated_taxes", "restockable", "fulfillable")]
        for col, flag in OPTIONAL.get(name, {}).items():
            if surface is not None and not getattr(surface, flag, True):
                columns.remove(col)
        with open(out_dir / f"{name}.csv", "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(columns)
            for row in rows[name]:
                writer.writerow([row.get(c, "") for c in columns])
        counts[name] = len(rows[name])
        readme.append(f"## {name}.csv ({len(rows[name]):,} rows)\n")
        readme.extend(f"- `{c}`: {DOCS[name][c]}" for c in columns)
        readme.append("")
    (out_dir / "README.md").write_text("\n".join(readme))
    return counts

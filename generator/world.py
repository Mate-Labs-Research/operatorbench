"""Synthetic store worlds: an event model of one online store's orders, with the ground truth of what really
happened (money collected, parcels that really left) kept beside the records the platform shows.

A world is generated from a seed. Families (families.py) ask questions about it and compute keys from the truth;
export.py writes the records a model sees.

Calibration (OperatorBench V1). Each store draws its own rates from the per-store distributions measured on real
stores with 100+ orders in October 2026, the held-out stores left out (fit_rates.py writes real_rates.json; rates.py
draws from it): basket size, catalog size, notes, tags, refund and refund-note shares, cancellations, edits, test
orders, gift cards, discount codes, presentment currencies, shipping abroad, order-number gaps, order sources,
fulfilment speed and split shipments, and every trap mechanism the families use at its measured rate. A store's
October volume follows the real October distribution; its export runs from mid-April 2026 and stays under 40 MB
unzipped (build 3: larger stores are capped). Quantities no
real measure pins down keep a design value; calibration_check.py lists them and compares 40 simulated stores with the
real distributions (CALIBRATION_REPORT.md).

Free text (order notes, staff notes, refund notes, tags) comes from texts.StoreVoice, one per store with its own
random stream, so the text never shifts the rest of the world's generation.

Second round (Mate's real-store mechanism catalogue: the mechanisms builders found in 104 real stores): cancellations recorded
only as refunds, return statuses most stores never set or leave open, Shop Cash, test orders without the test flag,
carriers that never report scans, refunds for goods kept or lost, shipping-only refunds, unsent lines refunded,
voided approvals whose refund record shows the amount, state retail delivery fees as tax lines, partner orders shown
paid with no payment, and free goods with paid shipping. Each is drawn per store (mechanism_draws) from its own named
uniform and decided per order on the World's second stream (r2), and its records show the truth only where real
records do: a note, a tag, a gateway, a missing scan.

Third round (build 2; the tell audit the paper describes): every store gets its own surface (surface.Surface, drawn
from its own stream, per-order choices on a third stream, r3): order-name format, hour-of-day profile, transit times,
display statuses (delivered, in transit, out for delivery, an attempted or failed delivery, labels never scanned,
fulfillments with no tracking, voided labels), decline codes from the platform's enum with processed_at set on
failures, approvals captured at checkout, sales-tax nexus states and local jurisdictions, shipping rates and titles,
campaigns, product promotions, cart tiers, loyalty rewards, staff discounts, single-use and creators' codes, a
returns-flow and a cancel note that dominate its refund notes, a dominant tag and order note, its own words for free
orders, add-on offers, set discounts and test orders, and catalogue habits (price endings, compare-at prices, default
variants, vendors, blank types). Sets are recorded as their pieces in one of the two ways real stores record them (the
set price spread across the pieces, or the pieces at their own prices with a bundle discount), with no group column.
"""

from __future__ import annotations

import datetime as dt
import math
import random
from collections import Counter
from dataclasses import dataclass, field
from itertools import accumulate
from zoneinfo import ZoneInfo

from catalog import (AB_TEST_TAGS, B2B_APPS, CARRIER_POOL, COUNTRIES_ABROAD, COUNTRY_TIMEZONES, DELIVERY_FEES,
                     EXPORT_SYNC_TAGS, GIFT_APPS, IMPORT_APPS, LINE_SUFFIXES, MARKETPLACES, NAME_PREFIXES,
                     ABROAD_SILENT, MIXED_CARRIERS, NAMED_CHANNELS, NO_FEED_CARRIERS, NO_FEED_SHARE_Q, OFFLINE_GATEWAY_NAMES,
                     OTHER_APPS,
                     PROCESSOR_POOL, PROVINCES, REPLACEMENT_GATEWAY_NAMES, RETURNS_APPS, SHOP_APP_SOURCE,
                     SHOP_CASH_AMOUNTS, STATES, STATIC_TAGS, TEST_CODES, TEST_PRODUCT_TITLES, TEST_TAG_WORDS,
                     TIMEZONES, VERTICALS)
from rates import N01, StoreDraws, quantile
from surface import CAMPAIGN_NAMES, TEST_LEXICONS, Surface, jurisdictions, zipf_cum
from texts import _NAMES, REF, StoreVoice, _style_tag

UTC = dt.timezone.utc
EXPORT_AT = dt.datetime(2026, 12, 1, 12, 0, tzinfo=UTC)
# Build 3: a store's export starts in mid-April 2026 (the earliest question asks about May), so its October volume can
# follow the real October distribution and its pack still stay under 40 MB (see make_config).
HISTORY_START = dt.date(2026, 4, 15)
HISTORY_DAYS = (EXPORT_AT.date() - HISTORY_START).days
AUTH_DAYS = 7  # a card approval can be captured for 7 days
CREDIT_GATEWAYS = ("shopify_store_credit", "gift_card")  # money back onto a gift card is store credit
OCTOBER = [dt.date(2026, 10, 1) + dt.timedelta(days=i) for i in range(30)]  # the real stores' window
# Export volume (build 3). Every per-order rate is calibrated per store; the store's October volume is its draw from
# the real October distribution (base rates), unless its whole history would pass 40 MB unzipped (measured: about
# 1,000 bytes per order plus 280 per line item), in which case the volume is capped (make_config).
PACK_MAX_BYTES = 40e6
SHIP_LAG_SCALE = 0.62  # lognormal median of the order-to-label lag relative to the store's measured median hours
RENEWAL_KEEP = 0.82  # a subscription renews each month with this chance
# What becomes of an order whose card approval lapses (real lapsed approvals, October 2026, n = 2,509): collected
# under a new approval or an invoice, typed in by hand, cancelled, shipped and never collected, never shipped.
LAPSE_OUTCOMES = (("repaid", 0.090), ("typed", 0.031), ("cancelled", 0.079), ("shipped_unpaid", 0.216),
                  ("stuck", 0.584))
# When a capture fails without a planned lapse, the shipped outcomes in the same proportions.
LAPSE_SHIPPED = (("repaid", 0.267), ("typed", 0.092), ("shipped_unpaid", 0.641))
HOUR_WEIGHTS = [1, .5, .3, .2, .2, .3, .6, 1, 1.5, 2, 2.2, 2.4, 2.5, 2.4, 2.3, 2.2, 2.2, 2.4, 2.8, 3.2, 3.4, 3.0, 2.2,
                1.5]
HOUR_CUM = list(accumulate(HOUR_WEIGHTS))
BARE_TYPES = ("Accessories", "Tools", "Merch", "Equipment", "Toys", "Treats", "Food", "Coffee", "Apparel", "Care",
              "Recovery", "Tea", "Candles", "Teaware", "Styling", "Feeding", "Nursery")
MODIFIERS = ["Duo", "Set", "Refill", "Travel", "Limited", "Mini", "Classic", "Everyday", "Pair", "Kit", "No. 2",
             "Edition", "Plus", "Signature"]
PLAN_NAMES = ["Subscribe & Save", "Delivery every 30 days", "Monthly subscription", "Auto-renew monthly",
              "Every month"]
VENDOR_WORDS = ["Goods", "Co.", "Supply", "Studio", "Works", "Collective", "Trading", "Labs", "Makers", "House",
                "Company", "Brands", "Outfitters", "Atelier", "Mill", "Provisions"]
TITLE_DESCRIPTORS = ["Classic", "Organic", "Premium", "Handmade", "Limited Edition", "Everyday", "Lightweight",
                     "Recycled", "Small Batch", "Gift-Ready", "Natural", "Essential", "Heavyweight", "Vintage Wash",
                     "Signature", "Bestseller", "New", "Eco", "Travel Size", "Family Size", "Value Pack", "2-Pack",
                     "Bundle", "Original", "Unscented", "Waterproof", "Soft-Touch", "Reusable", "Refillable"]
PRODUCT_TAG_WORDS = ["bestseller", "new", "gift-ideas", "sale", "core", "seasonal", "online-exclusive", "restocked",
                     "staff-pick", "holiday", "summer", "fall", "winter", "spring", "eco", "vegan", "limited",
                     "bundle-eligible", "final-sale", "featured", "clearance", "under-50", "gifts-for-her",
                     "gifts-for-him", "top-rated", "back-in-stock", "preorder", "collection-a", "collection-b"]


def cents(x: float) -> float:
    return float(round(x + 1e-9, 2))


# ---------------------------------------------------------------- records


@dataclass
class Product:
    id: str
    title: str
    product_type: str
    vendor: str
    variants: list  # [(variant_id, variant_title, sku, price)]
    taxable: bool = True
    requires_shipping: bool = True
    kind: str = "regular"  # regular | gift_card | protection | bundle
    components: list = field(default_factory=list)  # for bundles: [Product]
    compare_at: float | None = None  # the variants' compare-at price ratio (a store shows it on some products)
    tags: str = ""  # product tags (an optional export column)


@dataclass
class Customer:
    id: str
    first_order_at: dt.datetime | None = None


@dataclass
class TaxLine:
    title: str
    rate: float
    amount: float


@dataclass
class Line:
    id: str
    product: Product | None
    title: str
    variant_title: str
    variant_id: str | None
    sku: str
    qty: int
    unit: float
    product_type: str
    vendor: str
    taxable: bool
    requires_shipping: bool
    selling_plan: str | None = None
    line_alloc: list = field(default_factory=list)  # [(app index, amount)] line-level (automatic) discounts
    order_alloc: list = field(default_factory=list)  # [(app index, amount)] order-level code discounts
    tax_lines: list = field(default_factory=list)
    added: str = "checkout"  # checkout | post_purchase | edit
    added_at: dt.datetime | None = None
    group_id: str | None = None
    group_title: str | None = None
    group_qty: int | None = None
    compare_at: float | None = None

    @property
    def original_total(self) -> float:
        return cents(self.unit * self.qty)

    @property
    def line_discount(self) -> float:
        return cents(sum(a for _, a in self.line_alloc))

    @property
    def all_discount(self) -> float:
        return cents(sum(a for _, a in self.line_alloc) + sum(a for _, a in self.order_alloc))

    @property
    def discounted_total(self) -> float:  # after line-level discounts only (the platform's discounted_total)
        return cents(self.original_total - self.line_discount)

    @property
    def net(self) -> float:  # after every discount: what the customer pays for the line before tax
        return cents(self.original_total - self.all_discount)

    @property
    def tax(self) -> float:
        return cents(sum(t.amount for t in self.tax_lines))


@dataclass
class DiscountApp:
    index: int
    allocation_method: str
    target_selection: str
    target_type: str
    code: str | None
    title: str | None
    value_amount: float | None
    value_percentage: float | None


@dataclass
class Txn:
    id: str
    kind: str
    status: str
    gateway: str
    amount: float
    created_at: dt.datetime
    processed_at: dt.datetime | None = None
    error_code: str | None = None
    parent: "Txn | None" = None
    real_money: bool = True  # truth: did money really move (False for hand-typed replacement payments)
    after_expiry: bool = False  # a hand-entered payment after a lapsed approval: the records can't show it is fake


@dataclass
class RefundLine:
    line: Line
    qty: int
    subtotal: float
    tax: float
    restock: str  # RETURN | CANCEL | NO_RESTOCK


@dataclass
class Refund:
    id: str
    created_at: dt.datetime
    note: str | None
    lines: list
    shipping: float = 0.0
    shipping_tax: float = 0.0
    txns: list = field(default_factory=list)
    # return | cancel | exchange | retry | removal | never_shipped | adjustment, and (truth) kept: goods the customer
    # keeps (damaged, faulty, wrong) | lost: a parcel that never arrived | shipping: shipping alone | cancel_refund: an
    # order called off by a refund, never flagged cancelled | test_refund: a staff test order refunded
    kind: str = "return"
    logged: str | None = None  # the platform return this refund went through: RETURNED, IN_PROGRESS, RETURN_REQUESTED
    shown_amount: float | None = None  # the amount the refund record shows when no money moved (a voided approval)

    @property
    def amount(self) -> float:  # what the platform shows: successful refund transactions
        return cents(sum(t.amount for t in self.txns if t.kind == "REFUND" and t.status == "SUCCESS"))


@dataclass
class Fulfillment:
    id: str
    created_at: dt.datetime
    lines: list  # [(Line, qty)]
    status: str = "SUCCESS"
    display_status: str = "DELIVERED"
    in_transit_at: dt.datetime | None = None
    delivered_at: dt.datetime | None = None
    estimated_at: dt.datetime | None = None
    company: str | None = None
    tracking_ids: list = field(default_factory=list)
    really_shipped: bool = True  # truth
    shipped_at: dt.datetime | None = None  # truth: when the carrier really took the parcel
    updated_at: dt.datetime | None = None
    feed: bool = True  # False: a carrier that never reports scans (no in_transit_at or delivered_at is ever recorded)
    true_delivered: dt.datetime | None = None  # truth: delivery of a parcel whose carrier reports no scans


@dataclass
class Order:
    id: str
    number: int
    created_at: dt.datetime
    processed_at: dt.datetime
    kind: str  # web | subscription | replacement | wholesale | phone | pos | test | exchange | imported | tiktok | seeding
    customer: Customer | None
    ship_state: str | None
    bill_state: str | None
    lines: list = field(default_factory=list)
    shipping_title: str | None = None
    shipping_code: str | None = None
    shipping_price: float = 0.0
    shipping_discount: float = 0.0
    shipping_tax_lines: list = field(default_factory=list)
    apps: list = field(default_factory=list)
    txns: list = field(default_factory=list)
    refunds: list = field(default_factory=list)
    fulfillments: list = field(default_factory=list)
    tags: list = field(default_factory=list)
    note: object = None  # str, (template, other order) or a list of those; export.text() renders it
    test: bool = False
    tax_exempt: bool = False
    has_po: bool = False
    source: str = "web"
    cancelled_at: dt.datetime | None = None
    cancel_reason: str | None = None
    edited: bool = False
    ship_country: str = "US"
    presentment_currency: str | None = None
    replacement_of: "Order | None" = None
    exchange_of: "Order | None" = None
    truth: dict = field(default_factory=dict)
    export_at: dt.datetime = EXPORT_AT
    status_paid: bool = False  # created as paid with no payment recorded (a partner order billed by invoice)
    stale_shows_authorized: bool = True  # a lapsed approval still displays AUTHORIZED (most real ones do)
    name_fmt: str = "#{n}"  # the store's order-name format

    # ---- platform-derived values

    @property
    def name(self) -> str:
        return self.name_fmt.format(n=self.number)

    def checkout_lines(self):
        return [l for l in self.lines if l.added == "checkout"]

    @property
    def shipping_net(self) -> float:
        return cents(self.shipping_price - self.shipping_discount)

    @property
    def shipping_tax(self) -> float:
        return cents(sum(t.amount for t in self.shipping_tax_lines))

    def subtotal(self, lines=None) -> float:
        return cents(sum(l.net for l in (self.lines if lines is None else lines)))

    def tax_total(self, lines=None) -> float:
        return cents(sum(l.tax for l in (self.lines if lines is None else lines)) + self.shipping_tax)

    @property
    def total_price(self) -> float:
        return cents(self.subtotal() + self.shipping_net + self.tax_total())

    @property
    def original_total_price(self) -> float:
        lines = self.checkout_lines()
        return cents(self.subtotal(lines) + self.shipping_net + self.tax_total(lines))

    @property
    def total_discounts(self) -> float:
        return cents(sum(l.all_discount for l in self.lines) + self.shipping_discount)

    @property
    def cart_discount(self) -> float:
        return cents(sum(sum(a for _, a in l.order_alloc) for l in self.lines))

    def refunded_qty(self, line: Line) -> int:
        return sum(rl.qty for r in self.refunds for rl in r.lines if rl.line is line)

    @property
    def current_subtotal(self) -> float:
        return cents(self.subtotal() - sum(rl.subtotal for r in self.refunds for rl in r.lines))

    @property
    def current_tax(self) -> float:
        return cents(self.tax_total() - sum(rl.tax for r in self.refunds for rl in r.lines)
                     - sum(r.shipping_tax for r in self.refunds))

    @property
    def current_shipping(self) -> float:
        return cents(self.shipping_net - sum(r.shipping for r in self.refunds))

    @property
    def current_total(self) -> float:
        return cents(self.current_subtotal + self.current_shipping + self.current_tax)

    @property
    def current_discounts(self) -> float:
        removed = 0.0
        for r in self.refunds:
            for rl in r.lines:
                if rl.line.qty:
                    removed += rl.line.all_discount * rl.qty / rl.line.qty
        return cents(self.total_discounts - removed)

    @property
    def current_cart_discount(self) -> float:
        removed = 0.0
        for r in self.refunds:
            for rl in r.lines:
                if rl.line.qty:
                    removed += sum(a for _, a in rl.line.order_alloc) * rl.qty / rl.line.qty
        return cents(self.cart_discount - removed)

    def ok_txns(self, kinds):
        return [t for t in self.txns if t.kind in kinds and t.status == "SUCCESS"]

    @property
    def received(self) -> float:
        return cents(sum(t.amount for t in self.ok_txns(("SALE", "CAPTURE"))))

    @property
    def refunded(self) -> float:
        return cents(sum(t.amount for t in self.ok_txns(("REFUND",))))

    @property
    def net_payment(self) -> float:
        return cents(self.received - self.refunded)

    def open_auths(self, at=None):
        at = at or self.export_at
        out = []
        for t in self.ok_txns(("AUTHORIZATION",)):
            captured = any(c.parent is t and c.kind == "CAPTURE" and c.status == "SUCCESS" for c in self.txns)
            voided = any(c.parent is t and c.kind == "VOID" and c.status == "SUCCESS" for c in self.txns)
            if not captured and not voided:
                out.append(t)
        return out

    @property
    def financial_status(self) -> str:
        if self.cancelled_at and self.received == 0 and any(t.kind == "VOID" and t.status == "SUCCESS" for t in self.txns):
            return "VOIDED"
        received, refunded = self.received, self.refunded
        if received == 0:
            auths = self.open_auths()
            if auths:
                fresh = [a for a in auths if self.export_at - a.created_at < dt.timedelta(days=AUTH_DAYS)]
                return "AUTHORIZED" if fresh or self.stale_shows_authorized else "EXPIRED"
            if self.total_price == 0 or self.status_paid:
                return "PAID"
            return "PENDING"
        if refunded > 0 and refunded >= received - 0.005:
            return "REFUNDED"
        if refunded > 0:
            return "PARTIALLY_REFUNDED"
        if received < self.total_price - 0.005:
            return "PARTIALLY_PAID"
        return "PAID"

    @property
    def return_status(self) -> str:
        """The platform's return status: set only when a refund went through a logged return (stores that never log
        returns leave NO_RETURN on every order). A return still open shows its state even after the refund."""
        st = [r.logged for r in self.refunds if r.logged and r.created_at <= self.export_at]
        if not st:
            return "NO_RETURN"
        pending = [x for x in st if x != "RETURNED"]
        return pending[-1] if pending else "RETURNED"

    def shippable(self):
        return [l for l in self.lines if l.requires_shipping]

    def fulfilled_qty(self, line: Line) -> int:
        return sum(q for f in self.fulfillments if f.status == "SUCCESS" for l, q in f.lines if l is line)

    @property
    def fulfillment_status(self) -> str:
        lines = [l for l in self.shippable() if l.qty - self.refunded_qty(l) > 0 or self.fulfilled_qty(l) > 0]
        if not lines:
            return "FULFILLED" if any(f.status == "SUCCESS" for f in self.fulfillments) else "UNFULFILLED"
        done = [min(self.fulfilled_qty(l), l.qty) >= l.qty - self.refunded_qty(l) for l in lines]
        any_done = any(self.fulfilled_qty(l) > 0 for l in lines)
        if all(done):
            return "FULFILLED"
        return "PARTIALLY_FULFILLED" if any_done else "UNFULFILLED"

    def events(self):
        times = [self.created_at]
        times += [t.created_at for t in self.txns]
        times += [r.created_at for r in self.refunds]
        times += [f.updated_at or f.created_at for f in self.fulfillments]
        times += [l.added_at for l in self.lines if l.added_at]
        if self.cancelled_at:
            times.append(self.cancelled_at)
        return [t for t in times if t and t <= self.export_at]


# ---------------------------------------------------------------- the store


@dataclass
class StoreConfig:
    seed: int
    vertical: str
    tz: str
    orders_per_day: float
    capture: str  # auto | manual
    returns_portal: bool
    return_fee: float
    p_return: float
    p_store_credit: float
    p_exchange: float
    p_failed_refund: float
    p_replacement: float
    replacement_style: str
    replacement_gateway: str
    p_postpurchase: float
    p_postpurchase_decline: float
    p_phone: float
    p_adjust: float
    p_edit_add: float
    p_protection: float
    p_giftcard_line: float
    p_giftcard_pay: float
    p_split: float
    p_bundle: float
    p_guest: float
    migrated_on: dt.date | None
    never_scanned_on: dt.date | None
    false_fulfil_on: dt.date | None
    has_wholesale: bool
    has_pos: bool
    has_tiktok: bool
    free_ship_over: float
    sale_windows: list  # [(start date, end date, pct, title)]
    welcome_codes: list  # [(code, kind, value, min_subtotal)]
    other_codes: list
    ship_days_median: float
    country: str = "US"
    currency: str = "USD"
    manual_gateways: list = field(default_factory=lambda: ["manual"])
    returns_app: str = ""
    importer_app: str = ""
    marketplace_app: str = ""
    p_abroad: float = 0.0
    p_unscanned: float = 0.0
    p_glitch: float = 0.0  # labels on a reporting carrier taken with no event ever synced (build 3)
    p_relabel: float = 0.5
    p_imported_scanned: float = 0.7
    p_staff_exchange: float = 0.0
    p_app_shop_now: float = 0.0
    p_seeding: float = 0.0
    p_zero_replacement: float = 0.0
    gap_rate: float = 0.0
    count_lie_rate: float = 0.0
    prefixes: list = field(default_factory=list)
    # ---- V1 calibration (rates drawn from real per-store distributions; see rates.py)
    orders_30d_real: float = 0.0  # this store's draw from the real October volume distribution
    orders_30d: float = 0.0  # the simulated October volume (the real draw, capped by the pack size)
    growth: float = 1.6  # volume at the end of the history relative to its start
    peak_boost: float = 2.6
    weekend_factor: float = 0.85
    kind_mix: list = field(default_factory=list)  # [(kind, share of placed orders)]
    renewal_share: float = 0.0
    p_sub_start: float = 0.0
    plan_name: str = "Subscribe & Save"
    lines_mean: float = 1.7
    base_lines: float = 1.6
    p_more_lines: float = 0.4
    p_more_units: float = 0.15
    products_target: float = 30.0
    zipf_s: float = 1.0
    p_note: float = 0.0
    p_tag: float = 0.0
    tags_target: float = 10.0
    p_refund_note: float = 0.5
    p_exchange_note: float = 0.1
    p_cancel: float = 0.016
    p_test: float = 0.0
    p_edit_plain: float = 0.0
    p_code_new: float = 0.45
    p_code_other: float = 0.10
    p_web_typed: float = 0.0
    p_typed_draft: float = 1.0
    p_present_local: float = 0.0
    destinations: list = field(default_factory=list)  # [(country, currency, weight)]
    gap_mean: float = 1.0
    ship_lag_hours: float = 20.0
    saturday: bool = False
    always_open: bool = False  # labels made at any hour (a 3PL or an auto-fulfilment app)
    p_multi_parcel: float = 0.0
    p_false_fulfil: float = 0.0
    p_lapse: float = 0.0
    p_late_sync: float = 0.0
    marketplace_start: dt.date = HISTORY_START
    channels: list = field(default_factory=list)  # [(source, gateway, weight)]
    app_sources: list = field(default_factory=list)
    named_sources: list = field(default_factory=list)
    b2b_app: str = ""
    gift_app: str = ""
    carriers: list = field(default_factory=list)  # [(tracking company, weight)]
    processors: list = field(default_factory=list)  # [(gateway, share of online payments)]
    pos_cash: bool = False
    count_above: float = 0.0
    count_below: float = 0.0
    import_tagged: bool = False
    export_sync_tag: str | None = None
    p_export_sync_tag: float = 0.0
    # ---- second round: mechanisms from Mate's real-store catalogue; 0 / None = absent
    p_cancel_refund: float = 0.0  # web and subscription orders called off by a full refund, never flagged cancelled
    return_logging: bool = False  # returns go through the platform's return records (else NO_RETURN everywhere)
    p_log: float = 0.0  # share of returns, kept-item and lost-parcel refunds that go through a logged return
    p_return_open: float = 0.0  # share of logged returns left open (in progress or requested) once refunded
    p_kept: float = 0.06  # share of refunds after delivery where the customer keeps the goods (damaged, wrong)
    p_shop_cash: float = 0.0  # online orders placed in the shopping app and paid partly or wholly with Shop Cash
    tests_per_day: float = 0.0  # test orders staff place without the test flag
    ab_window: tuple | None = None  # (first day, last day, tag): a campaign tag containing "test" on real orders
    p_ab_tag: float = 0.0
    no_feed_carrier: str | None = None  # a carrier that never reports scans, and its share of labels
    p_no_feed: float = 0.0
    p_lost_refund: float = 0.0  # shipped orders refunded because the parcel never arrived (instead of a reship)
    p_ship_refund: float = 0.0  # orders with shipping charged that get shipping alone refunded
    p_oos_refund: float = 0.0  # multi-line orders with a line refunded before it was sent (out of stock)
    void_shows_amount: bool = False  # a cancelled approval-only order's refund record shows the voided amount
    rdf: bool = False  # collects state retail delivery fees, recorded as tax lines
    p_partner: float = 0.0  # partner orders created paid with no payment recorded (billed by invoice)
    partner_price: float = 0.6
    p_gift_paid_ship: float = 0.0  # goods given free while the customer pays for shipping
    rates: dict = field(default_factory=dict)  # every calibrated draw, for describe() and the calibration report


def volume_shape(cfg: StoreConfig, day: dt.date) -> float:
    """Relative order volume on a day: growth over the history, peak season, sale events and weekends."""
    growth = 1.0 + (cfg.growth - 1.0) * (day - HISTORY_START).days / HISTORY_DAYS
    season = 1.0
    if dt.date(day.year, 11, 20) <= day <= dt.date(day.year, 12, 5):
        season = cfg.peak_boost
    elif day.month == 12:
        season = 1.0 + 0.3 * (cfg.peak_boost - 1.0)
    elif day.month in (1, 2):
        season = 0.8
    for start, end, _, _ in cfg.sale_windows:
        if start <= day <= end:
            season *= 1.8
    if day.weekday() >= 5:
        season *= cfg.weekend_factor
    return growth * season


def expected_distinct(n: int, s: float, draws: float) -> float:
    """Expected distinct products seen in `draws` picks from n products with Zipf(s) popularity."""
    w = [1.0 / (k ** s) for k in range(1, n + 1)]
    total = sum(w)
    return sum(1.0 - math.exp(-draws * x / total) for x in w)


def catalog_size(target: float, s: float, draws: float, cap: int = 3000) -> int:
    """Smallest catalog whose expected distinct products sold in a month reaches the target (within the cap)."""
    lo, hi = max(4, int(target * 0.8)), cap
    if lo >= hi or expected_distinct(hi, s, draws) < target:
        return min(cap, max(lo, int(min(target * 1.5, 2 * draws + 4))))
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if expected_distinct(mid, s, draws) >= target:
            hi = mid
        else:
            lo = mid
    return hi


def _weighted_pick(r: random.Random, pool, k: int):
    """k distinct items from [(item, weight)] by weight, without replacement."""
    items = list(pool)
    out = []
    while items and len(out) < k:
        total = sum(w for _, w in items)
        x = r.random() * total
        for i, (item, w) in enumerate(items):
            x -= w
            if x <= 0:
                out.append(item)
                items.pop(i)
                break
        else:
            out.append(items.pop()[0])
    return out


def _lognormal(u: float, median: float, sigma: float, lo: float, hi: float) -> float:
    z = N01.inv_cdf(min(max(u, 1e-9), 1 - 1e-9))
    return min(hi, max(lo, median * math.exp(sigma * z)))


def _interp(u: float, points, lo: float, hi: float) -> float:
    """Piecewise-linear quantile function through [(q, value)], held at lo below the first and at hi above the last."""
    pts = [(0.0, lo)] + list(points) + [(1.0, hi)]
    for (q0, v0), (q1, v1) in zip(pts, pts[1:]):
        if u <= q1:
            return v0 + (v1 - v0) * (u - q0) / max(1e-12, q1 - q0)
    return hi


def mechanism_draws(d: StoreDraws, cfg: "StoreConfig") -> dict:
    """Per-store draws for the mechanisms of Mate's real-store catalogue (its "Simulator coverage" section and
    proposals), each from its own named uniform so no other draw moves. Prevalence is the share of
    real stores where the families that look for the mechanism found it; rates come from the builders' counts (about
    one month of orders per store) or the base-rate study where it measures them."""
    u = d.u
    out = {}
    # Presence draws sit above the target share of stores, because a small store often shows none in a month.
    # cancellations recorded only as refunds: R1 13/15, R3 8/15, R4 7/14 stores (target about 70%); median 0.9 per
    # 1,000 orders
    out["p_cancel_refund"] = (_lognormal(u("cancel_refund:level"), 0.9e-3, 1.0, 1.5e-4, 1e-2)
                              if u("cancel_refund") < 0.95 else 0.0)
    # return records: about half of stores never set a return status; the rest log most returns, leaving about 1 in
    # 1,000 orders' returns open after the refund
    out["return_logging"] = cfg.returns_portal and u("return_logging") < 0.72
    share = u("return_logging:share")
    out["p_log"] = (1.0 if share < 0.6 else 0.9 + 0.25 * (share - 0.6)) if out["return_logging"] else 0.0
    out["p_return_open"] = 0.02 + 0.08 * u("return_open") if out["return_logging"] else 0.0
    out["p_kept"] = 0.03 + 0.07 * u("kept")
    # Shop Cash: 402 of 536 real stores (75%) took it in October; 7.9 payments per 1,000 orders pooled, median about
    # 2 per 1,000 among stores with it, almost all on the shopping app's orders
    out["p_shop_cash"] = (_lognormal(u("shop_cash:level"), 2.5e-3, 0.8, 5e-4, 1.5e-2)
                          if u("shop_cash") < 0.85 else 0.0)
    # test orders without the test flag: about 35% of stores, 1-4 a month
    out["tests_per_day"] = (0.7 + 3.3 * u("unflagged_test:level")) / 30.4 if u("unflagged_test") < 0.35 else 0.0
    out["p_ab_tag"] = 0.2 + 0.3 * u("ab_test:share") if u("ab_test") < 0.05 else 0.0
    # carriers that never send scans: 177 of 531 base-rate stores (33%); their share of labels there (qB2)
    if u("no_feed") < 0.33:
        pool = NO_FEED_CARRIERS[cfg.country]
        x, acc = u("no_feed:carrier") * sum(w for _, w in pool), 0.0
        out["no_feed_carrier"] = pool[-1][0]
        for name, wgt in pool:
            acc += wgt
            if x <= acc:
                out["no_feed_carrier"] = name
                break
        out["p_no_feed"] = _interp(u("no_feed:share"), NO_FEED_SHARE_Q, 0.004, 0.9)
    else:
        out["no_feed_carrier"], out["p_no_feed"] = None, 0.0
    # refunds for goods not sent back: R5 found them at 15 of 15 stores, about 2 per 1,000 orders with kept items;
    # parcels lost in transit refunded instead of resent
    out["p_lost_refund"] = (_lognormal(u("lost_refund:level"), 6e-4, 0.9, 1e-4, 5e-3)
                            if u("lost_refund") < 0.85 else 0.0)
    # shipping or fee refunds with no product: R1 11/15, R5 9/15; about 0.9 per 1,000 orders
    out["p_ship_refund"] = (_lognormal(u("ship_refund:level"), 2.5e-3, 0.8, 2e-4, 1e-2)
                            if u("ship_refund") < 0.80 else 0.0)
    # out-of-stock lines refunded before they were sent, on orders that otherwise shipped: R5 11/15, R1 8/15
    out["p_oos_refund"] = (_lognormal(u("oos_refund:level"), 2.5e-3, 1.0, 3e-4, 2e-2)
                           if u("oos_refund") < 0.70 else 0.0)
    # a cancelled approval's refund record carries the voided amount ("Order canceled") at most approval stores
    out["void_shows_amount"] = cfg.capture == "manual" and u("void_record") < 0.6
    # Colorado and Minnesota retail delivery fees as tax lines: 11 of 15 real sales-tax stores
    out["rdf"] = cfg.country == "US" and u("rdf") < 0.92
    # partner orders shown paid with no payment (billed by invoice): 20 of 104 real tasks
    if u("partner") < 0.18:
        out["p_partner"] = 0.003 + 0.017 * u("partner:share")
        out["partner_price"] = 1.0 if u("partner:price") < 0.3 else 0.5 + 0.2 * u("partner:price:level")
    else:
        out["p_partner"], out["partner_price"] = 0.0, 0.6
    # goods given free while the customer pays real money for shipping: about half of R1 and R3 stores
    out["p_gift_paid_ship"] = (_lognormal(u("gift_paid_ship:level"), 5e-4, 0.8, 1e-4, 3e-3)
                               if u("gift_paid_ship") < 0.5 else 0.0)
    return out


def make_config(seed: int, vertical: str | None = None, country: str | None = None,
                volume_scale: float = 1.0) -> StoreConfig:
    r = random.Random(seed * 7919 + 17)  # design choices no real measure pins down
    d = StoreDraws(seed)  # rates drawn from the real per-store distributions
    vertical = vertical or r.choice(sorted(VERTICALS))
    country = country or ("CA" if r.random() < 0.25 else "US")
    spec = VERTICALS[vertical]
    tz = r.choice(COUNTRY_TIMEZONES[country])
    words = ["WELCOME", "HELLO", "FIRST", "JOIN", "NEWBIE", "START", "HI"]
    w1, w2 = r.sample(words, 2)
    pct1, val2 = r.choice([10, 15, 20]), r.choice([10, 15, 20, 25])
    welcome = [(f"{w1}{pct1}", "pct", pct1, 0.0), (f"{w2}{val2}", "fixed", float(val2), float(r.choice([50, 60, 75])))]
    other = [(f"{r.choice(['SUNNY', 'TRAIL', 'COZY', 'BLOOM', 'NORTH', 'TIDE', 'MAPLE', 'EMBER'])}{r.choice([15, 20])}", "pct", r.choice([15, 20]), 0.0),
             ("FREESHIP", "ship", 0.0, 0.0),
             (f"VIP{r.choice([25, 30])}", "pct", r.choice([25, 30]), 0.0)]
    sale_windows = [
        (dt.date(2025, 11, 27), dt.date(2025, 12, 2), r.choice([20, 25, 30]), "Black Friday"),
        (dt.date(2026, 5, r.choice([20, 21, 22])), dt.date(2026, 5, 26), r.choice([15, 20]), "Memorial Day Sale"),
        (dt.date(2026, 9, r.choice([3, 4])), dt.date(2026, 9, 8), r.choice([15, 20, 25]), "Labor Day Sale"),
    ]

    # ---- order volume: the store's quantile of the real October volume sets the size of its export
    real_30d = d.q("orders_30d")
    lines_mean = d.q("lines_per_order", with_volume=True)

    # ---- where orders come from, as shares of all orders
    # Subscription verticals sit higher in the renewal-share distribution and the others lower (they never pass its
    # 80th percentile); over the catalog's verticals the two mixtures add up to the real distribution exactly.
    u_sub, p_s, c_s = d.u("src_subscription"), sum(1 for v in VERTICALS.values() if v[3]) / len(VERTICALS), 0.8
    a_s = (1 - (1 - p_s) / c_s) / p_s
    if spec[3]:
        u_sub = u_sub / a_s if u_sub <= a_s * c_s else (1 - p_s) + p_s * u_sub
    else:
        u_sub = c_s * u_sub
    renew = d.q("src_subscription", u=u_sub)
    mkt, pos = d.q("src_marketplace"), d.q("src_pos")
    draft, app, named = d.q("src_draft"), d.q("src_app_id"), d.q("src_other_named")
    total = renew + mkt + pos + draft + app + named
    if total > 0.95:
        f = 0.95 / total
        renew, mkt, pos, draft, app, named = (x * f for x in (renew, mkt, pos, draft, app, named))
    web = 1.0 - (renew + mkt + pos + draft + app + named)  # the online store

    # ---- rare mechanisms (zero-inflated lognormal fits; rates per order unless noted)
    typed_repl = d.zi("rate_typed_replacement", cap=0.01)
    zero_repl = d.zi("rate_zero_replacement", cap=0.04)
    typed_staff = d.zi("rate_typed_staff", cap=0.05)
    typed_app = d.zi("rate_typed_app", cap=0.15)
    lapse = d.zi("rate_lapsed_approval", cap=0.01)
    failed = d.zi("rate_failed_refund", cap=0.2)  # per order with a refund record
    exch = d.zi("rate_exchange", cap=0.85)  # per order with a refund record
    pp = d.zi("rate_postpurchase", cap=0.08)  # per online-store order
    edit_add = d.zi("rate_edit_add", cap=0.05)
    unscanned = d.zi("rate_unscanned", cap=0.06)  # per tracked label
    false_ff = d.zi("rate_false_fulfilment", cap=0.02)
    test = d.zi("rate_test", cap=0.05)
    gap = d.zi("rate_gap", cap=0.05)  # orders followed by a gap in the numbering

    # ---- refunds, returns, exchanges, cancellations
    returns_portal = r.random() < 0.7  # not measured
    return_fee = r.choice([0.0, 0.0, 0.0, 0.0, 0.0, 5.0, 7.5, 10.0])  # not measured (build 3: a minority of portals)
    refund_share, cancel_share = d.q("refund_share"), d.q("cancel_share")
    # A cancelled order carries a refund record, so cancellations stay within the store's refund records (real
    # stores: cancellations are about a quarter of refunded orders at the median).
    cancel_share = min(cancel_share, 0.5 * refund_share)
    web_family = web + app + named  # orders of kind "web" (online store and other web-like channels), upper bound
    # price adjustments refunded after the sale: base_rates_v1 finds price-adjustment wording on refunds at 42% of
    # stores (p75 0.6% of noted refunds, p90 2.7%); build 3 gives the rest none
    p_adjust = 0.0 if r.random() < 0.55 else min(math.exp(r.uniform(math.log(0.0003), math.log(0.004))),
                                                 0.25 * refund_share / max(0.05, web_family))
    pp_decline = r.uniform(0.10, 0.18)  # not observable
    p_cancel = min(0.25, cancel_share / max(0.05, web_family + renew + mkt))
    returnable = max(0.05, web_family + renew + mkt + 0.5 * draft) * 0.92
    p_return = min(0.6, max(0.3 * refund_share,
                            refund_share - cancel_share - p_adjust * web_family - pp * pp_decline * web) / returnable)
    p_staff_exchange = 1.0 if (exch > 0 and not returns_portal) else r.choice([0.0, r.uniform(0.1, 0.4)])
    # The measured rates are per order with a refund record; the simulator applies them per return (exchanges only to
    # online orders with a customer), so they are scaled by refunded orders per eligible return.
    guest = d.q("guest_share")
    returns = max(1e-6, p_return * returnable)
    p_failed = min(0.3, failed * refund_share / returns)
    p_exch = min(0.9, exch * refund_share / max(1e-6, p_return * 0.92 * web_family * (1 - guest)))
    exch_orders = p_return * p_exch * web_family * 0.92 * (1 - guest)  # exchange orders, as a share of all orders

    # ---- $0 orders: exchanges, free replacements, and the rest as gifted, sample and free-gift orders
    zero_share = d.q("zero_total_share")
    residual = max(0.0, zero_share - exch_orders - zero_repl)
    mkt_samples = min(residual * r.uniform(0.3, 0.7), 0.8 * mkt) if mkt > 0.002 else 0.0
    seeding = min(residual - mkt_samples, 0.8 * draft)
    app_typed = min(typed_app, app)
    app_room = max(0.0, app - app_typed - exch_orders * (1 - p_staff_exchange))
    gift_app = min(max(0.0, residual - mkt_samples - seeding), app_room)
    app_web = max(0.0, app_room - gift_app)

    # ---- draft orders: free replacements, staff exchanges, gifted orders, phone and invoice orders, wholesale
    rest_draft = max(0.0, draft - typed_repl - zero_repl - seeding - exch_orders * p_staff_exchange)
    has_wholesale = rest_draft > 0 and r.random() < 0.5
    wholesale = rest_draft * r.uniform(0.1, 0.4) if has_wholesale else 0.0
    phone = rest_draft - wholesale
    p_typed_draft = min(1.0, typed_staff / rest_draft) if rest_draft > 0 else 0.0  # genuine typed payments
    web_typed = max(0.0, typed_staff - rest_draft)  # the rest: online orders settled by hand later

    placed = max(0.05, 1.0 - renew)
    kind_mix = [("tiktok", (mkt - mkt_samples) / placed), ("pos", pos / placed), ("phone", phone / placed),
                ("wholesale", wholesale / placed), ("b2b", app_typed / placed), ("seeding", seeding / placed),
                ("sample", mkt_samples / placed), ("gift_app", gift_app / placed), ("app_web", app_web / placed),
                ("named_web", named / placed), ("test", test)]
    web_family_placed = (web + app_web + named) / placed

    # ---- baskets and catalog
    units_per_line = d.q("units_per_line")
    products_target = d.q("distinct_products", with_volume=True)
    pieces = len(spec[2][1]) if spec[2] else 0
    p_bundle = r.uniform(0.04, 0.10) if pieces else 0.0  # not measured
    # not measured in the base rates; set so non-shipping, untaxable lines are about as rare as in real stores' records
    # (a fraction of a percent of lines at the median store, a fifth at the 90th percentile)
    p_protection = r.choice([0.0, 0.0, 0.0, r.uniform(0.12, 0.5)])
    p_giftcard_line = r.uniform(0.002, 0.012)
    room = 0.6 * (lines_mean - 1.0)
    extra = p_bundle * pieces + p_protection * web_family_placed
    if extra + p_giftcard_line > room and extra > 0:
        f = max(0.0, room - p_giftcard_line) / extra
        p_bundle, p_protection = p_bundle * f, p_protection * f
    base_lines = max(1.0, lines_mean - p_bundle * pieces - p_protection * web_family_placed - p_giftcard_line)

    # ---- notes, tags, edits, codes, gift cards
    edited = d.q("edited_share")
    code_share = d.q("code_share")
    c_web = min(0.95, code_share / max(0.05, web_family))
    p_code_other = c_web / (4.5 * 0.72 + 0.28)
    p_code_new = min(0.92, 4.5 * p_code_other)
    if p_code_new >= 0.92:
        p_code_other = min(0.95, max(0.0, (c_web - 0.92 * 0.72) / 0.28))

    # ---- geography: shipping abroad and the currencies shoppers see (drawn at one quantile: real stores that ship
    # abroad more also present more orders in the shopper's currency)
    u_abroad = d.u("abroad")
    p_abroad = quantile("abroad_share", u_abroad)
    present = quantile("foreign_presentment_share", u_abroad)
    d.drawn["abroad_share"], d.drawn["foreign_presentment_share"] = p_abroad, present
    pool = sorted(((c, cur, (wu if country == "US" else wc)) for c, (cur, wu, wc) in COUNTRIES_ABROAD.items()
                   if c != country and (wu if country == "US" else wc) > 0), key=lambda x: -x[2])
    reach = max(1, int(round(math.exp(r.uniform(0.0, math.log(len(pool)))))))
    destinations = [(c, cur, w * r.uniform(0.5, 1.5)) for c, cur, w in pool[:reach]]

    # ---- fulfilment: speed, split shipments, labels never scanned, lines marked sent that never left
    multi = d.q("multi_fulfilled_share")
    p_more_lines = 1.0 - 1.0 / base_lines
    p_more_units = 1.0 - 1.0 / max(1.0, units_per_line)
    multi_line = min(0.95, p_more_lines + p_bundle + (1 - p_more_lines) * p_more_units)  # orders a parcel can split
    p_split = r.uniform(0.012, 0.03)  # backorders: not measured (real packs show few partly fulfilled orders)
    if false_ff > 0:
        p_split = max(p_split, min(0.5, false_ff / (0.6 * max(0.05, multi_line))))
    backorder_share = p_split * multi_line
    p_false_fulfil = min(0.9, false_ff / backorder_share) if false_ff > 0 else 0.0
    p_multi_parcel = min(0.95, max(0.0, (multi - backorder_share) / max(0.05, multi_line)))
    p_relabel = r.uniform(0.3, 0.8)  # not measured
    # Build 3: a label with no carrier event on a carrier that reports events (base rates: 0.17% of labels at the
    # median store) was not always left uncollected. Some were taken and their tracking never synced (no one chased
    # them: no reship, no refund); the rest were never collected, and those always leave a trace (the label printed
    # again, or the items sent again on a later order), within the store's measured rate of replacement orders.
    glitch = r.uniform(0.35, 0.85)
    never_rate = min(unscanned * (1.0 - glitch), typed_repl + zero_repl)
    p_unscanned = min(0.15, never_rate / (1.0 - p_relabel))
    p_glitch = max(0.0, unscanned - never_rate)

    # ---- payments: card, wallet and BNPL gateways, typed payment names, card approvals
    n_proc = max(1, int(round(d.q("gateways_processor"))))
    others = _weighted_pick(r, [((g, rng), p) for g, p, rng in PROCESSOR_POOL], n_proc - 1)
    shares = [(g, r.uniform(*rng)) for g, rng in others]
    processors = [("shopify_payments", max(0.4, 1.0 - sum(s for _, s in shares)))] + shares
    # Build 3: Shop Pay Installments is paid through shopify_payments (base_rates_v1 q01 shows no gateway of its own)
    spi = sum(s for g, s in processors if g == "shop_pay_installments")
    processors = [(g, s + spi if g == "shopify_payments" else s) for g, s in processors if g != "shop_pay_installments"]
    manual_gateways = ["manual"] + ([r.choice(OFFLINE_GATEWAY_NAMES)] if r.random() < 0.10 else [])
    replacement_gateway = r.choice(REPLACEMENT_GATEWAY_NAMES) if r.random() < 0.005 else "manual"
    capture = "manual" if lapse > 0 else "auto"
    sp_share = processors[0][1] / sum(s for _, s in processors)
    p_lapse = min(0.2, lapse / 0.91 / max(0.05, (web_family + renew) * sp_share)) if lapse > 0 else 0.0

    # ---- channels and apps (fictional app ids, each store its own draw from a role's pool)
    channels = []
    if mkt > 0:
        picks = _weighted_pick(r, [((s, g), w) for s, g, w in MARKETPLACES], 1 + (r.random() < 0.3))
        channels = [(s, g, r.uniform(0.3, 1.0)) for s, g in picks]
    carriers = [(c, r.uniform(0.2, 1.0)) for c, p in CARRIER_POOL[country] if r.random() < p]
    if not carriers:
        carriers = [(CARRIER_POOL[country][0][0], 1.0)]
    migrated = r.random() < 0.065  # 2.6% of real stores back-dated orders by 30+ days in 90 days; 2.5 quarters here

    cfg = StoreConfig(
        seed=seed, vertical=vertical, tz=tz, orders_per_day=0.0, capture=capture, returns_portal=returns_portal,
        return_fee=return_fee, p_return=p_return,
        p_store_credit=r.choice([0.0, 0.0, r.uniform(0.02, 0.12), r.uniform(0.1, 0.35)]),  # pooled 3.8%: shape assumed
        p_exchange=p_exch, p_failed_refund=p_failed,
        p_replacement=0.0, replacement_style="note", replacement_gateway=replacement_gateway,
        p_postpurchase=pp, p_postpurchase_decline=pp_decline, p_phone=phone / placed, p_adjust=p_adjust,
        p_edit_add=min(0.08, edit_add / max(0.05, web_family + phone)), p_protection=p_protection,
        p_giftcard_line=p_giftcard_line,
        p_giftcard_pay=min(0.3, d.q("giftcard_pay_share") / max(0.05, web_family)),
        p_split=p_split, p_bundle=p_bundle, p_guest=guest,
        migrated_on=dt.date(2026, 5, r.randint(3, 12)) if migrated else None,
        never_scanned_on=None, false_fulfil_on=None,
        has_wholesale=has_wholesale, has_pos=pos > 0, has_tiktok=mkt > 0,
        free_ship_over=float(r.choice([50, 75, 100])), sale_windows=sale_windows, welcome_codes=welcome,
        other_codes=other, ship_days_median=0.0, country=country, currency="CAD" if country == "CA" else "USD",
        manual_gateways=manual_gateways,
        returns_app=_weighted_pick(r, RETURNS_APPS, 1)[0], importer_app=_weighted_pick(r, IMPORT_APPS, 1)[0],
        marketplace_app=channels[0][0] if channels else "",
        p_abroad=p_abroad, p_unscanned=p_unscanned, p_relabel=p_relabel, p_imported_scanned=r.uniform(0.5, 0.9),
        p_glitch=p_glitch,
        p_staff_exchange=p_staff_exchange, p_app_shop_now=r.choice([0.0, r.uniform(0.15, 0.45)]),
        p_seeding=seeding / placed,
        p_zero_replacement=(zero_repl / (typed_repl + zero_repl)) if typed_repl + zero_repl > 0 else 1.0,
        gap_rate=gap, prefixes=r.sample(NAME_PREFIXES, r.randint(3, 7)),
        orders_30d_real=real_30d, growth=math.exp(r.gauss(math.log(1.6), 0.35)),
        peak_boost=r.uniform(1.6, 3.2), weekend_factor=r.uniform(0.75, 1.05), kind_mix=kind_mix,
        renewal_share=renew, plan_name=r.choice(PLAN_NAMES),
        lines_mean=lines_mean, base_lines=base_lines, p_more_lines=p_more_lines,
        p_more_units=p_more_units, products_target=products_target,
        zipf_s=r.uniform(0.8, 1.15),
        p_note=d.q("note_share"), p_tag=d.q("tag_share"), tags_target=d.q("distinct_tags", with_volume=True),
        p_refund_note=d.q("refund_note_share"),
        p_exchange_note=r.uniform(0.5, 1.0) if r.random() < 0.08 else r.uniform(0.0, 0.08),  # pooled 9%: shape assumed
        p_cancel=p_cancel, p_test=test,
        p_edit_plain=max(0.0, edited - pp * web - edit_add) / placed,
        p_code_new=p_code_new, p_code_other=p_code_other,
        p_web_typed=min(0.5, web_typed / max(0.05, web)), p_typed_draft=p_typed_draft,
        p_present_local=min(1.0, present / p_abroad) if p_abroad > 0 else 0.0, destinations=destinations,
        gap_mean=max(1.0, d.q("missing_per_gap")), ship_lag_hours=d.q("ship_lag_hours_median"),
        saturday=r.random() < 0.3, always_open=r.random() < 0.35, p_multi_parcel=p_multi_parcel, p_false_fulfil=p_false_fulfil, p_lapse=p_lapse,
        p_late_sync=d.q("late_sync_share") if mkt > 0 else 0.0,
        marketplace_start=HISTORY_START + dt.timedelta(days=r.randint(0, 120)), channels=channels,
        app_sources=_weighted_pick(r, OTHER_APPS, r.randint(1, 4)),
        named_sources=r.sample(NAMED_CHANNELS, r.randint(1, 2)),
        b2b_app=_weighted_pick(r, B2B_APPS, 1)[0], gift_app=_weighted_pick(r, GIFT_APPS, 1)[0],
        carriers=carriers, processors=processors, pos_cash=pos > 0 and r.random() < 0.55,
        count_above=d.q("count_above_share"), count_below=d.q("count_below_share"),
        import_tagged=r.random() < 1 / 3,
        export_sync_tag=r.choice(EXPORT_SYNC_TAGS) if r.random() < 0.05 else None,
        p_export_sync_tag=r.uniform(0.5, 1.0),
    )
    cfg.count_lie_rate = cfg.count_above
    cfg.ship_days_median = cfg.ship_lag_hours / 24.0
    mech = mechanism_draws(d, cfg)
    for k, v in mech.items():
        setattr(cfg, k, v)
    if cfg.p_ab_tag:
        start = dt.date(2026, 6, 1) + dt.timedelta(days=int(160 * d.u("ab_test:start")))
        cfg.ab_window = (start, start + dt.timedelta(days=14 + int(28 * d.u("ab_test:length"))),
                         AB_TEST_TAGS[int(d.u("ab_test:tag") * len(AB_TEST_TAGS)) % len(AB_TEST_TAGS)])
    if cfg.p_partner:
        cfg.kind_mix = cfg.kind_mix + [("partner", cfg.p_partner)]
    cfg.p_replacement = typed_repl + zero_repl  # replacement orders per order; reships of lost labels are part of it
    # Volume: subscriptions first (their start rate does not depend on the volume), then the daily volume that makes
    # the whole history, renewals included, hold the export's number of orders.
    days = [HISTORY_START + dt.timedelta(days=i) for i in range(HISTORY_DAYS)]
    shape = {day: volume_shape(cfg, day) for day in days}
    first = max(HISTORY_START, cfg.migrated_on or HISTORY_START)  # no subscription starts before a migration
    can_subscribe = web_family_placed * (1 - guest)
    if renew > 0:
        # a subscription started on day d renews every 30 days while kept; exactly one renewal can fall in October
        exposure = sum(shape[day] * RENEWAL_KEEP ** -(-(OCTOBER[0] - day).days // 30)
                       for day in days if first <= day < OCTOBER[0])
        cfg.p_sub_start = min(0.8, renew / (1 - renew) * sum(shape[day] for day in OCTOBER)
                              / max(1e-9, exposure * can_subscribe))
    last = days[-1]
    renewals = sum(shape[day] * sum(RENEWAL_KEEP ** k for k in range(1, 16) if day + dt.timedelta(days=30 * k) <= last)
                   for day in days if day >= first) * cfg.p_sub_start * can_subscribe
    # Build 3: the October volume is the store's draw from the real October distribution (base rates), unless the
    # whole history would pass the pack-size cap (40 MB unzipped); then the volume is capped.
    oct_shape = sum(shape[day] for day in OCTOBER)
    per_day = real_30d * (1.0 - renew) / max(1e-9, oct_shape)
    cap = 0.9 * PACK_MAX_BYTES / (1000 + 280 * lines_mean)
    cfg.orders_per_day = per_day * min(1.0, cap / max(1e-9, per_day * (sum(shape.values()) + renewals))) * volume_scale
    export_orders = cfg.orders_per_day * (sum(shape.values()) + renewals)
    cfg.orders_30d = cfg.orders_per_day * oct_shape / (1.0 - renew)
    cfg.rates = dict(d.drawn)
    cfg.rates.update(orders_30d_sim=cfg.orders_30d, export_orders=export_orders, web_share=web,
                     exchange_orders=exch_orders, seeding_share=seeding,
                     sample_share=mkt_samples, gift_app_share=gift_app, app_web_share=app_web, phone_share=phone,
                     wholesale_share=wholesale, app_typed_share=app_typed, typed_replacement=typed_repl,
                     zero_replacement=zero_repl, typed_staff=typed_staff)
    cfg.rates.update({f"mech_{k}": v for k, v in mech.items()})
    return cfg


class World:
    def __init__(self, seed: int, export_at: dt.datetime | None = None, vertical: str | None = None,
                 country: str | None = None, volume_scale: float = 1.0):
        self.cfg = make_config(seed, vertical, country, volume_scale)
        cfg = self.cfg
        # a carrier that never reports scans takes its drawn share of the store's labels
        self.dead_carrier = cfg.no_feed_carrier
        self.carriers = list(cfg.carriers)
        if self.dead_carrier is not None:
            live = [(c, w) for c, w in self.carriers if c != self.dead_carrier] or [(CARRIER_POOL[cfg.country][0][0], 1.0)]
            share = min(0.9, max(0.001, cfg.p_no_feed))
            self.carriers = live + [(self.dead_carrier, share / (1 - share) * sum(w for _, w in live))]
        self._carrier_base = list(self.carriers)
        self.carrier_cum = list(accumulate(w for _, w in self.carriers))
        self.processor_cum = list(accumulate(s for _, s in cfg.processors))
        self.export_at = export_at or EXPORT_AT
        self._feeds(seed)
        self.r = random.Random(seed)
        # the catalogue mechanisms' own stream: their decisions never move the draws of the earlier mechanisms
        self.r2 = random.Random(f"storesim21:mechanisms:{seed}")
        # the surface's per-order stream (titles, codes, statuses, error codes): the vocabulary never moves the
        # mechanisms the families count
        self.r3 = random.Random(f"storesim21:surface-orders:{seed}")
        self.staff_customer = None  # the staff account test orders are placed on
        self.partners = []  # retail partners' customer records (their orders are billed by invoice)
        self.test_product = None
        self.voice = StoreVoice(random.Random(seed * 7919 + 13), country=cfg.country, vertical=cfg.vertical)
        self.zone = ZoneInfo(cfg.tz)
        spec = VERTICALS[cfg.vertical]
        self.desc, self.catalog_spec, self.bundle_spec = spec[0], spec[1], spec[2]
        self.subscriptions = cfg.p_sub_start > 0
        self.counters = {}
        self.orders: list[Order] = []
        self.customers: list[Customer] = []
        self.number = 0
        r = self.r
        self._vendor = f"{r.choice(cfg.prefixes or ['House'])} {r.choice(['Goods', 'Co.', 'Supply', 'Studio', 'Works', 'Collective', 'Trading'])}"
        self.surface = Surface(seed, cfg, self._vendor)
        # wallets and BNPL as the store's records name them (build 3); the shares, and so processor_cum, stay put
        cfg.processors = [(self.surface.gateway_name(g), s) for g, s in cfg.processors]
        mix = dict(cfg.kind_mix)
        app_share = mix.get("app_web", 0.0) + mix.get("named_web", 0.0) + mix.get("b2b", 0.0)
        self.p_app_lag = min(1.0, self.surface.app_lag_share / app_share) if app_share > 1e-6 else 0.0
        if self.surface.extra_carriers:  # carriers the store uses now and then (a regional carrier, a partner abroad)
            total = sum(w for _, w in self.carriers)
            rr = random.Random(f"storesim21:carriers:{seed}")
            self.carriers = self.carriers + [(c, total * rr.uniform(0.002, 0.03)) for c in self.surface.extra_carriers
                                             if c not in dict(self.carriers)]
            self.carrier_cum = list(accumulate(w for _, w in self.carriers))
        self.voice.test_words = TEST_LEXICONS[self.surface.test_lexicon][3]
        self.hour_cum = list(accumulate(self.surface.hour_weights(HOUR_WEIGHTS)))
        self.products = self._catalog()
        self.regular = [p for p in self.products if p.kind == "regular"]
        self.regular_cum = list(accumulate(w for p, w in zip(self.products, self.product_weights) if p.kind == "regular"))
        self.bundles = [p for p in self.products if p.kind == "bundle"]
        self._promotions()
        sf = self.surface
        self.gift_card = Product(self._id("P"), sf.r.choice(("Gift Card", "Gift Card", "E-Gift Card", "Digital Gift Card")),
                                 sf.giftcard_type, self.vendor, [(self._id("V"), "$50", "GC-50", 50.0)],
                                 taxable=False, requires_shipping=False, kind="gift_card")
        self.protection = Product(self._id("P"), sf.r.choice(("Package Protection", "Shipping Protection", "Order Protection",
                                                              "Shipping Insurance")),
                                  sf.protection_type, f"{sf.apps['ops'].split()[0]} Protect",
                                  [(self._id("V"), sf.default_variant_title or "Standard", "PROT-" + sf.apps['ops'][:3].upper(), 0.0)],
                                  taxable=False, requires_shipping=False, kind="protection")
        self.weights = self._state_weights()
        self.state_cum = list(accumulate(self.weights[1]))
        self.nexus = self._nexus()
        self.us_states = list(STATES)
        self.us_cum = list(accumulate(STATES[s][3] for s in self.us_states))
        self.ca_provinces = list(PROVINCES)
        self.ca_cum = list(accumulate(PROVINCES[s][2] for s in self.ca_provinces))
        self.dest_cum = list(accumulate(w for _, _, w in cfg.destinations))
        self.kinds = [k for k, _ in cfg.kind_mix]
        self.kind_cum = list(accumulate(p for _, p in cfg.kind_mix))
        self.channel_cum = list(accumulate(w for _, _, w in cfg.channels))
        self.r.choice(["GIFTED", "PRSEND", "COLLAB100", "SEEDING", "CREATOR"])  # (kept: the stream's draws stay put)
        self.zero_seed_code = self.surface.seed_code
        self.exchange_tag = self.voice.conventions.get("exchange")
        self.import_tag = self.voice.conventions.get("imported") if cfg.import_tagged else None
        self.import_gateways = ["stripe", "paypal", "manual", "authorize_net"]
        self.import_gateway_weights = [self.r.uniform(0.3, 1.0), self.r.uniform(0.1, 0.5), self.r.uniform(0.0, 0.15), self.r.uniform(0.0, 0.4)]
        self._tag_setup()
        self.build()

    # ------------------------------------------------------------ helpers

    def _feeds(self, seed: int):
        """Which carriers' tracking reaches the store (build 3). Base rates (qB2, store x carrier, labels 14+ days
        old): a third of stores have a carrier whose labels never show an event (the no-feed carrier, above); about
        a quarter have a regional or marketplace carrier whose labels show events only sometimes (14% / 55% / 86% of
        its labels without one; drawn here at 22%, the national carriers' rates being near those of the reporting
        ones); on carriers that report, 0.17% of labels at the median store have none. A store's feed for a carrier
        can also stop for a few days, and a partner abroad reports only some parcels. Parcels with no event on such
        carriers were taken all the same."""
        fr = random.Random(f"storesim21:feeds:{seed}")
        cfg = self.cfg
        self.mixed_carrier, self.p_mixed_silent = None, 0.0
        if fr.random() < 0.26:
            pool = [(c, x) for c, x in MIXED_CARRIERS[cfg.country] if c != self.dead_carrier]
            name = fr.choices([c for c, _ in pool], [x for _, x in pool])[0]
            # its share of the store's labels and of them the share with no event (qB2 groups with 10-98% of labels
            # without an event, 20+ labels: 26% of stores)
            share = _interp(fr.random(), [(0.1, 0.006), (0.25, 0.029), (0.5, 0.26), (0.75, 0.68), (0.9, 0.84)], 0.002, 0.9)
            live = [(c, w) for c, w in self.carriers if c != name]
            total = sum(w for _, w in live)
            self.carriers = live + [(name, share / (1 - share) * total)] if total > 0 else [(name, 1.0)]
            self.carrier_cum = list(accumulate(w for _, w in self.carriers))
            self.mixed_carrier = name
            self.p_mixed_silent = _interp(fr.random(), [(0.1, 0.14), (0.25, 0.31), (0.5, 0.6), (0.75, 0.84),
                                                         (0.9, 0.93)], 0.1, 0.97)
        # one store in eight loses one carrier's tracking feed for a few days, well before the export; those labels
        # come out of the store's measured rate of labels with no event on a carrier that reports (cfg.p_glitch)
        self.outages = {}
        reporting = [c for c, _ in self.carriers if c not in (self.dead_carrier, self.mixed_carrier)]
        if reporting and fr.random() < 0.12:
            carrier = reporting[0] if fr.random() < 0.6 else fr.choice(reporting)
            span = (self.export_at - dt.timedelta(days=25)) - (dt.datetime.combine(HISTORY_START, dt.time(), UTC)
                                                               + dt.timedelta(days=20))
            days = 0.0
            for _ in range(fr.choice((1, 1, 1, 2))):
                start = dt.datetime.combine(HISTORY_START, dt.time(), UTC) + dt.timedelta(days=20) + span * fr.random()
                length = fr.uniform(1, 5)
                days += length
                self.outages.setdefault(carrier, []).append((start, start + dt.timedelta(days=length)))
            share = dict(self.carriers)[carrier] / sum(w for _, w in self.carriers)
            cfg.p_glitch = max(0.0, cfg.p_glitch - share * days / HISTORY_DAYS)

    def in_outage(self, company, t: dt.datetime, margin_days: float = 0.0) -> bool:
        pad = dt.timedelta(days=margin_days)
        return any(a - pad <= t <= b + pad for a, b in self.outages.get(company, ()))

    @property
    def vendor(self) -> str:
        return getattr(self, "_vendor", "House brand")

    def _id(self, prefix: str) -> str:
        self.counters[prefix] = self.counters.get(prefix, 0) + 1
        return f"{prefix}{self.counters[prefix]:07d}"

    def local(self, t: dt.datetime) -> dt.datetime:
        return t.astimezone(self.zone)

    def at_local(self, day: dt.date, hour: float) -> dt.datetime:
        h = int(hour)
        m = int((hour - h) * 60)
        s = self.r.randint(0, 59)
        return dt.datetime(day.year, day.month, day.day, h, m, s, tzinfo=self.zone).astimezone(UTC)

    def _state_weights(self):
        if self.cfg.country == "CA":
            states = list(PROVINCES)
            weights = [PROVINCES[s][2] * self.r.uniform(0.6, 1.4) for s in states]
        else:
            states = list(STATES)
            weights = [STATES[s][3] * self.r.uniform(0.6, 1.4) for s in states]
        return states, weights

    def _nexus(self):
        """The states where this store collects sales tax: its home state and enough of the others (most populous
        first, with noise) that taxed orders reach the store's drawn share (real stores tax 13% / 56% / 87% of
        orders). None: a Canadian store, which collects in every province."""
        cfg, sf = self.cfg, self.surface
        if cfg.country != "US":
            return None
        r = random.Random(f"storesim21:nexus:{cfg.seed}")
        states, weights = self.weights
        total = sum(weights)
        taxable = {s_: w for s_, w in zip(states, weights) if STATES[s_][0] > 0}
        home = r.choices(sorted(taxable), [taxable[s_] for s_ in sorted(taxable)])[0]
        target = sf.tax_target / max(0.05, 1.0 - cfg.p_abroad)
        noise = {s_: math.exp(r.gauss(0, 0.9)) for s_ in sorted(taxable)}
        ranked = sorted((s_ for s_ in taxable if s_ != home), key=lambda s_: (-taxable[s_] * noise[s_], s_))
        nexus, got = {home}, taxable[home] / total
        for s_ in ranked:
            if got >= target:
                break
            nexus.add(s_)
            got += taxable[s_] / total
        return nexus

    def pick_destination(self):
        """Country, region code and presentment currency for a new order."""
        cfg, r = self.cfg, self.r
        if cfg.p_abroad and cfg.destinations and r.random() < cfg.p_abroad:
            country, currency, _ = r.choices(cfg.destinations, cum_weights=self.dest_cum)[0]
            if country == "US":
                region = r.choices(self.us_states, cum_weights=self.us_cum)[0]
            elif country == "CA":
                region = r.choices(self.ca_provinces, cum_weights=self.ca_cum)[0]
            else:
                region = None
            return country, region, (currency if r.random() < cfg.p_present_local else None)
        return cfg.country, self.pick_state(), None

    def pick_state(self) -> str:
        return self.r.choices(self.weights[0], cum_weights=self.state_cum)[0]

    def _titles(self, n: int):
        """n distinct (type index, title) pairs: the vertical's own words first, then the store's collection names,
        modifiers and suffixes for bigger catalogs."""
        r, spec = self.r, self.catalog_spec

        def noun(ptype):
            return ptype[:-1] if ptype.endswith("s") and ptype not in ("Accessories", "Pants", "Glasses") else ptype

        base = []
        for ti, (ptype, _, words, _) in enumerate(spec):
            for w in r.sample(words, max(2, round(len(words) * r.uniform(0.6, 1.0)))):
                base.append((ti, w))
        r.shuffle(base)
        out, seen = [], set()

        extra = self.surface.title_extra
        xr = random.Random(f"storesim21:titles:{self.cfg.seed}")

        def add(ti, w, prefix, suffix):
            ptype = spec[ti][0]
            title = w if ptype in BARE_TYPES else f"{w} {noun(ptype)}".strip()
            if prefix:
                title = f"{prefix} {title}"
            title += suffix
            k = int(extra + xr.random()) if extra > 0 else 0
            if k > 0:
                words = xr.sample(TITLE_DESCRIPTORS, min(k, 4))
                form = xr.randrange(3)
                title = (f"{title} - {' '.join(words)}" if form == 0 else
                         f"{' '.join(words)} {title}" if form == 1 else f"{title} | {' '.join(words)}")
            elif extra < 0 and suffix and xr.random() < -extra:
                title = title[: -len(suffix)]
            if title not in seen:
                seen.add(title)
                out.append((ti, w, title))

        for ti, w in base:
            if len(out) >= n:
                break
            add(ti, w, r.choice(self.cfg.prefixes) if r.random() < 0.4 else None, r.choice(LINE_SUFFIXES))
        all_words = [(ti, w) for ti, (_, _, words, _) in enumerate(spec) for w in words]
        prefixes = list(self.cfg.prefixes)
        tries = 0
        while len(out) < n and tries < 60 * n:
            tries += 1
            ti, w = r.choice(base if r.random() < 0.6 else all_words)
            if r.random() < 0.35:
                w = f"{w} {r.choice(MODIFIERS)}"
            if len(out) > 8 * len(prefixes) and r.random() < 0.3:
                prefixes.append(r.choice(NAME_PREFIXES))
            add(ti, w, r.choice(prefixes) if r.random() < 0.75 else None, r.choice(LINE_SUFFIXES))
        return out

    def _price(self, cr: random.Random, x: float) -> float:
        """A catalogue price near x, ending as this store's prices end (.99, .95, .00 or other cents)."""
        a99, a95, a00 = self.surface.price_mix
        e = cr.random()
        if e < a99:
            return round(x) - 0.01
        if e < a99 + a95:
            return round(x) - 0.05
        if e < a99 + a95 + a00:
            return float(round(x))
        return cents(round(x) + cr.choice((-0.51, -0.25, -0.1, 0.5, 0.25, -0.49, 0.45, -0.21, 0.75, -0.65)))

    def _catalog(self):
        r, cfg, sf = self.r, self.cfg, self.surface
        cr = random.Random(f"storesim21:catalog-style:{cfg.seed}")  # the store's catalogue habits
        # product lines sold in a month at the store's real volume (build 3: a store whose export is capped below its
        # real volume keeps the catalogue of its real size, so its products per order stay those of its size)
        draws = max(cfg.orders_30d, cfg.orders_30d_real) * cfg.base_lines * 0.9
        n = catalog_size(cfg.products_target, cfg.zipf_s, draws)
        vendors = [self.vendor] + [f"{cr.choice(NAME_PREFIXES)} {cr.choice(VENDOR_WORDS)}" for _ in range(sf.n_vendors - 1)]
        vendor_cum = zipf_cum(len(vendors), 1.0)
        sku_style = cr.randrange(4)
        tag_pool = cr.sample(PRODUCT_TAG_WORDS, cr.randint(4, 12))
        self.inventory = {}
        products = []

        def sku(stem, i, k):
            if cr.random() < sf.p_blank_sku:
                return ""
            if sku_style == 0:
                return f"{stem}{i + 10:03d}-{k + 1:02d}"
            if sku_style == 1:
                return f"{stem}-{i + 10:03d}-{k + 1}"
            if sku_style == 2:
                return f"{100000 + 37 * i + k}"
            return f"{stem[:2]}{i + 10:04d}{chr(65 + k % 26)}"

        for i, (ti, w, title) in enumerate(self._titles(n)):
            ptype, (lo, hi), _, variants = self.catalog_spec[ti]
            price = self._price(cr, r.uniform(lo, hi))
            stem = "".join(ch for ch in w.upper() if ch.isalpha())[:4] or "SKU"
            if cr.random() < sf.p_default_variant:
                variants = [sf.default_variant_title]
            vs = [(self._id("V"), v, sku(stem, i, k), price) for k, v in enumerate(variants)]
            vendor = vendors[0] if len(vendors) == 1 else cr.choices(vendors, cum_weights=vendor_cum)[0]
            prod = Product(self._id("P"), title, "" if cr.random() < sf.p_blank_type else ptype, vendor, vs)
            if cr.random() < sf.p_compare_at:
                prod.compare_at = cr.choice((1.15, 1.2, 1.25, 1.3, 1.4, 1.5))
            prod.tags = ", ".join(cr.sample(tag_pool, cr.randint(1, min(4, len(tag_pool)))) + ([ptype.lower()] if ptype else []))
            for v in vs:
                self.inventory[v[0]] = int(cr.lognormvariate(math.log(80), 1.1)) if cr.random() < 0.94 else -cr.randint(0, 12)
            products.append(prod)
        if self.bundle_spec:
            btype, comps, (lo, hi) = self.bundle_spec
            set_word = btype[:-1] if btype.endswith("s") else btype
            name_style = cr.randrange(3)
            comp_products = []
            for c in comps:
                n_ = r.randint(10, 99)  # (the stream's draws stay put)
                title = c if name_style == 0 else (f"{set_word} - {c}" if name_style == 1 else f"{c} ({set_word})")
                vt = cr.choice((sf.default_variant_title, sf.default_variant_title, set_word, "One Size", "Standard"))
                stem = "".join(ch for ch in c.upper() if ch.isalpha())[:4] or "PC"
                vid = self._id("V")
                comp_products.append(Product(self._id("P"), title, btype, self.vendor, [(vid, vt, sku(stem, n_, 0), 0.0)]))
                self.inventory[vid] = int(cr.lognormvariate(math.log(60), 1.0))
            price = float(round(r.uniform(lo, hi)))
            set_sku = f"SET-{r.randint(100, 999)}"
            # the pieces' own prices: above the set price in all (a store that prices sets by discount shows them)
            uplift, ws = cr.uniform(1.15, 1.4), [cr.uniform(0.6, 1.4) for _ in comps]
            for comp, wgt in zip(comp_products, ws):
                single = self._price(cr, max(4.0, price * uplift * wgt / sum(ws)))
                vid, vt, csku, _ = comp.variants[0]
                comp.variants = [(vid, vt, csku, single)]
            bundle = Product(self._id("P"), f"{set_word} ({len(comps)} pieces)", btype,
                             self.vendor, [(self._id("V"), "Set", set_sku, price)], kind="bundle",
                             components=comp_products)
            products.append(bundle)
        # popularity: Zipf over a random order of the catalog
        ranks = list(range(len(products)))
        r.shuffle(ranks)
        self.product_weights = [(1.0 / (rank + 1) ** cfg.zipf_s) if p.kind == "regular" else 0.0
                                for p, rank in zip(products, ranks)]
        return products

    def sale_pct(self, t: dt.datetime):
        day = self.local(t).date()
        for start, end, pct, title in self.cfg.sale_windows:
            if start <= day <= end:
                return pct, title
        return None, None

    # ------------------------------------------------------------ text

    def add_note(self, o: Order, text, other: Order | None = None):
        """Add a note to an order (staff append to what is there). A note that names another order is kept as
        (template, order) until order numbers are final; export.text() fills it in."""
        if not text:
            return
        part = (text, other) if other is not None else text
        if o.note is None:
            o.note = part
        elif isinstance(o.note, list):
            o.note.append(part)
        else:
            o.note = [o.note, part]

    def refund_note(self, kind: str | None, amount: float | None = None, reason_words: bool = True) -> str | None:
        """The note on a new refund record, as often as this store leaves one (its measured rate). Build 3: on refunds
        that are not returns, most stores name the reason in a few set words (not on an order called off by a refund
        alone, whose notes stay as varied as before: the real packs' notes seldom say cancel there)."""
        if kind is None or self.r.random() >= self.cfg.p_refund_note:
            return None
        sf = self.surface
        reason = sf.reason_notes.get(kind) if reason_words else None
        if reason and self.r3.random() < sf.p_reason_note:
            return self.r3.choice(reason)
        return self.voice.refund_note(kind, amount=amount, require=True)

    def tag(self, o: Order, kind: str):
        t = self.voice.tag(kind)
        if t and t not in o.tags:
            o.tags.append(t)
        return t

    def _tag_setup(self):
        """This store's automatic tags (apps and workflows) on top of the voice's everyday tags, sized to the store's
        measured share of tagged orders and number of distinct tags."""
        cfg, r, v = self.cfg, self.r, self.voice
        miss = 1.0
        for kind, p in v.noise:
            miss *= 1.0 - p * v.tag_apply.get(kind, 0.8)
        self.p_auto_tag = max(0.0, min(1.0, 1.0 - (1.0 - cfg.p_tag) / max(1e-9, miss)))
        target = max(0.0, cfg.tags_target - len(v.noise))
        k = int(round(target)) if target <= 40 else r.randint(15, 40)
        k = max(1, min(len(STATIC_TAGS), k))
        self.auto_tags = r.sample(STATIC_TAGS, k)
        tr = random.Random(f"storesim21:tag-style:{cfg.seed}")
        if tr.random() < 0.6:  # the store's apps and workflows write tags in its own style
            self.auto_tags = list(dict.fromkeys(_style_tag(t, v.tag_style) for t in self.auto_tags))
        # build 3: how steeply the store's automatic tags fall off is the store's own (surface)
        self.auto_tag_cum = list(accumulate(1.0 / (i + 1) ** self.surface.tag_zipf for i in range(len(self.auto_tags))))
        rest = target - k
        self.batch_tags = rest >= 25 and r.random() < 0.5
        if self.batch_tags:
            rest -= 22  # one batch tag per working day
        self.p_affiliate, self.affiliates = 0.0, []
        if rest > 1 and k:
            tagged = max(1.0, cfg.orders_30d * cfg.p_tag)
            stem = r.choice(["aff", "ref", "creator", "partner", "ambassador"])
            self.affiliates = [f"{stem}-{i}" for i in r.sample(range(1000, 99999), int(rest * 1.25) + 1)]
            self.p_affiliate = min(1.0, 2.0 * rest / tagged)

    def add_text(self, o: Order, t: dt.datetime, first_order: bool):
        """Everyday notes and tags, at this store's measured rates."""
        cfg, r, v = self.cfg, self.r, self.voice
        if r.random() < cfg.p_note:
            customer = r.random() < 0.67
            sf, r3 = self.surface, self.r3
            x = r3.random()
            if x < sf.p_dominant_note:  # the note the store's checkout or app writes again and again
                text = sf.dominant_note
            elif x < sf.p_dominant_note + (1.0 - sf.p_dominant_note) * sf.p_structured_note:
                text = sf.structured(r3, self.local(t).date(), first_name=r3.choice(_NAMES))
            else:
                text = v.customer_note() if customer else v.staff_note("generic", require=True)
            self.add_note(o, text)
        self.add_tags(o, t, first_order)

    def add_tags(self, o: Order, t: dt.datetime, first_order: bool = False):
        """Everyday tags (the voice's) and this store's automatic tags (apps and workflows), on any order."""
        cfg, r, v = self.cfg, self.r, self.voice
        sf = self.surface
        new = []
        for kind, p in v.noise:  # the voice's everyday tags; first-order and repeat tags only where true
            if kind == "first_order" and not first_order or kind == "repeat" and (first_order or not o.customer):
                continue
            if r.random() < p:
                tag = v.tag(kind)
                if tag and tag not in o.tags and tag not in new:
                    new.append(tag)
        if self.auto_tags and r.random() < self.p_auto_tag:
            n = 1 + (r.random() < sf.p_tag2) + (r.random() < sf.p_tag3)
            for tag in r.choices(self.auto_tags, cum_weights=self.auto_tag_cum, k=n):
                if tag not in o.tags and tag not in new:
                    new.append(tag)
            if self.batch_tags and r.random() < 0.7:
                new.append(f"batch-{self.local(t):%m%d}")
            if self.p_affiliate and r.random() < self.p_affiliate:
                new.append(r.choice(self.affiliates))
        # the store's dominant tag (its main app or workflow) on its drawn share of the tagged orders; build 3: on
        # most stores the other apps tag only some of those orders, so the main tag often stands alone
        if (o.tags or new) and sf.dominant_tag not in o.tags and self.r3.random() < sf.dominant_tag_top:
            o.tags.insert(0, sf.dominant_tag)
            if new and self.r3.random() >= sf.p_cotag:
                new = []
        o.tags.extend(new)
        if cfg.export_sync_tag and r.random() < cfg.p_export_sync_tag:
            o.tags.append(cfg.export_sync_tag)

    # ------------------------------------------------------------ building orders

    def new_line(self, product: Product, variant, qty: int, unit: float | None = None, added="checkout", added_at=None,
                 selling_plan=None) -> Line:
        vid, vtitle, sku, price = variant
        return Line(self._id("L"), product, product.title, vtitle, vid, sku, qty, price if unit is None else unit,
                    product.product_type, product.vendor, product.taxable, product.requires_shipping,
                    selling_plan=selling_plan, added=added, added_at=added_at,
                    compare_at=(cents(price * product.compare_at) if product.compare_at and price > 0 else None))

    def add_bundle(self, order: Order, bundle: Product, qty: int):
        """A set sold as one product, recorded as its component pieces in this store's style (real stores: the set
        price spread across the pieces, below their single prices; or the pieces at their own prices with an
        automatic bundle discount that brings them to the set price). The records carry no group: the pieces share
        the set's product type, and their prices or the discount on them are what show they make one set."""
        price = bundle.variants[0][3]
        singles = [c.variants[0][3] for c in bundle.components]
        gid = self._id("G")
        lines = []
        if self.surface.set_style == "discount":
            for comp in bundle.components:
                lines.append(self.new_line(comp, comp.variants[0], qty))
        else:
            shares = [cents(price * x / sum(singles)) for x in singles]
            shares[-1] = cents(price - sum(shares[:-1]))
            for comp, share in zip(bundle.components, shares):
                lines.append(self.new_line(comp, comp.variants[0], qty, unit=share))
        for line in lines:
            line.group_id, line.group_title, line.group_qty = gid, bundle.title, qty
            order.lines.append(line)
        if self.surface.set_style == "discount":
            disc = cents(sum(l.original_total for l in lines) - price * qty)
            if disc > 0:
                title = self.surface.bundle_title.replace("{set}", bundle.title.split(" (")[0])
                order.truth.setdefault("bundle_discounts", []).append((lines, disc, title))

    def pick_qty(self) -> int:
        q = 1
        while q < 12 and self.r.random() < self.cfg.p_more_units:
            q += 1
        return q

    def pick_items(self, order: Order, t: dt.datetime):
        cfg, r = self.cfg, self.r
        n = 1
        while n < 12 and r.random() < cfg.p_more_lines:
            n += 1
        for _ in range(n):
            for _attempt in range(3):  # a variant already in the cart is picked again
                p = r.choices(self.regular, cum_weights=self.regular_cum)[0]
                variant = r.choice(p.variants)
                if not any(l.variant_id == variant[0] for l in order.lines):
                    order.lines.append(self.new_line(p, variant, self.pick_qty()))
                    break
        if self.subscriptions and order.kind == "web" and r.random() < cfg.p_sub_start:
            for i, line in enumerate(order.lines):
                if i == 0 or r.random() < 0.4:
                    line.selling_plan = cfg.plan_name
                    line.unit = cents(line.unit * 0.9)
        if self.bundles and r.random() < cfg.p_bundle:
            self.add_bundle(order, self.bundles[0], r.choices([1, 2], [0.9, 0.1])[0])
        if r.random() < cfg.p_giftcard_line:
            amount = float(r.choice([25, 50, 100]))
            gv = (self.gift_card.variants[0][0], f"${amount:.0f}",
                  self.surface.giftcard_sku.format(a=int(amount)), amount)
            order.lines.append(self.new_line(self.gift_card, gv, 1, unit=amount))

    def apply_discounts(self, order: Order, t: dt.datetime, new_customer: bool):
        """The order's discounts: a set's own price, a sale event or store campaign on every eligible line, or the
        store's product promotions; then a code (welcome, campaign, creator or a single-use code), a cart tier or a
        loyalty reward."""
        cfg, r, sf, r3 = self.cfg, self.r, self.surface, self.r3
        apps = []
        for lines, amount, title in order.truth.pop("bundle_discounts", []):  # a set's automatic price
            app = DiscountApp(len(apps), "ACROSS", "ENTITLED", "LINE_ITEM", None, title, amount, None)
            apps.append(app)
            self.spread(lines, app.index, amount, line_level=True)
        pct, title = self.sale_pct(t)
        eligible = [l for l in order.lines if l.product and l.product.kind == "regular" and not l.selling_plan
                    and not l.line_alloc]
        if pct and eligible:
            app = DiscountApp(len(apps), "EACH", "ENTITLED", "LINE_ITEM", None, sf.sale_title(title, pct), None,
                              float(pct))
            apps.append(app)
            for l in eligible:
                l.line_alloc.append((app.index, cents(l.original_total * pct / 100)))
        elif eligible:
            camp = self.campaign_at(t)
            if camp:
                cpct, ctitle = camp
                app = DiscountApp(len(apps), "EACH", "ENTITLED", "LINE_ITEM", None, ctitle, None, float(cpct))
                apps.append(app)
                for l in eligible:
                    l.line_alloc.append((app.index, cents(l.original_total * cpct / 100)))
            else:
                promos = self.promos_at(t)
                hits = {}
                for l in eligible:
                    promo = promos.get(l.product.id)
                    if promo and r3.random() < sf.p_promo_line:
                        hits.setdefault(promo, []).append(l)
                for (ptitle, ppct), ls in sorted(hits.items()):
                    app = DiscountApp(len(apps), "EACH", "ENTITLED", "LINE_ITEM", None, ptitle, None, float(ppct))
                    apps.append(app)
                    for l in ls:
                        l.line_alloc.append((app.index, cents(l.original_total * ppct / 100)))
        code = None
        if order.kind == "web":
            if new_customer and r.random() < cfg.p_code_new:
                code = r.choice(cfg.welcome_codes)
            elif r.random() < cfg.p_code_other:
                code = self.other_code(r.choice(cfg.other_codes))
            elif new_customer is False and r.random() < 0.03:
                code = r.choice(cfg.welcome_codes)  # a returning customer reusing a welcome code
        base_lines = [l for l in order.lines if l.product and l.product.kind in ("regular",) or l.group_id]
        base = cents(sum(l.discounted_total for l in base_lines))
        if code and not pct:
            ccode, kind, value, min_sub = code
            if kind == "ship":
                order.truth["ship_code"] = ccode
                app = DiscountApp(len(apps), "EACH", "ALL", "SHIPPING_LINE", ccode, None, None, 100.0)
                apps.append(app)
                order.truth["pending_ship_discount"] = True
            elif base >= min_sub and base > 0:
                if kind == "pct":
                    app = DiscountApp(len(apps), "ACROSS", "ALL", "LINE_ITEM", ccode, None, None, float(value))
                    total = cents(base * value / 100)
                else:
                    app = DiscountApp(len(apps), "ACROSS", "ALL", "LINE_ITEM", ccode, None, float(value), None)
                    total = min(cents(value), base)
                apps.append(app)
                self.spread(base_lines, app.index, total)
        elif not code and not pct and order.kind == "web" and base > 0:
            tier = next(((a, b) for a, b in reversed(sf.tiers) if base >= a), None) if sf.tiers else None
            if tier and r3.random() < sf.p_tier:
                a, b = tier
                app = DiscountApp(len(apps), "ACROSS", "ALL", "LINE_ITEM", None, sf.tier_form.format(a=a, b=b),
                                  float(b), None)
                apps.append(app)
                self.spread(base_lines, app.index, min(cents(b), base))
            elif sf.p_loyalty and new_customer is False and r3.random() < sf.p_loyalty:
                x = r3.choice((5, 5, 10, 10, 15, 20, 25))
                app = DiscountApp(len(apps), "ACROSS", "ALL", "LINE_ITEM", None,
                                  sf.loyalty_form.format(x=x, pts=x * 100), float(x), None)
                apps.append(app)
                self.spread(base_lines, app.index, min(cents(x), base))
        order.apps = apps

    def manual_discount(self, o: Order):
        """A discount staff add by hand on a draft or phone order, titled in their own words."""
        sf, r3 = self.surface, self.r3
        lines = [l for l in o.lines if l.product and l.product.kind == "regular"]
        base = cents(sum(l.discounted_total for l in lines))
        if base <= 0:
            return
        if r3.random() < 0.6:
            pct = r3.choice((5, 10, 10, 15, 20, 25, 30))
            total, value = cents(base * pct / 100), (None, float(pct))
        else:
            amount = float(r3.choice((5, 10, 15, 20, 25, 50)))
            total, value = min(amount, base), (amount, None)
            pct = round(100 * total / base)
        app = DiscountApp(len(o.apps), "ACROSS", "ALL", "LINE_ITEM", None, sf.manual_title(r3, pct, self.voice),
                          value[0], value[1])
        o.apps.append(app)
        self.spread(lines, app.index, total)

    def other_code(self, code):
        """A code other than the welcome codes: one of the store's single-use codes (email, SMS, loyalty, winback),
        a creator's code, a campaign code, or one of its standing codes."""
        sf, r3 = self.surface, self.r3
        if r3.random() < min(0.95, 2.0 * sf.unique_code_share):
            if r3.random() < 0.7:
                return (sf.unique_code(r3), "pct", r3.choice((10, 10, 15, 15, 20, 25)), 0.0)
            return (sf.unique_code(r3), "fixed", float(r3.choice((5, 10, 10, 15, 20))), 0.0)
        x = r3.random()
        if sf.creator_codes and x < 0.35:
            c, v = r3.choice(sf.creator_codes)
            return (c, "pct", v, 0.0)
        if x < 0.7:
            c, v = r3.choice(sf.campaign_codes)
            return (c, "pct", v, 0.0)
        return code

    def _promotions(self):
        """The store's campaigns (sitewide percent-off windows besides the sale events questions ask about) and its
        product promotions, month by month, with their titles."""
        sf, cfg = self.surface, self.cfg
        pr = random.Random(f"storesim21:promotions:{cfg.seed}")
        sale_days = set()
        for start, end, _, _ in cfg.sale_windows:
            d = start
            while d <= end:
                sale_days.add(d)
                d += dt.timedelta(days=1)
        self.campaign_days = {}
        n = int(round(sf.campaign_rate * 5 * pr.uniform(0.7, 1.3)))
        plans = []
        for _ in range(n):
            start = HISTORY_START + dt.timedelta(days=pr.randint(0, HISTORY_DAYS - 10))
            plans.append((start, start + dt.timedelta(days=pr.randint(1, 9)), pr.choice(CAMPAIGN_NAMES),
                          pr.choice((10, 15, 20, 25, 30))))
        if pr.random() < 0.7:  # this year's Black Friday weekend
            start = dt.date(2026, 11, pr.choice((20, 23, 25, 26, 27)))
            plans.append((start, dt.date(2026, 12, 1), pr.choice(("Black Friday", "BFCM", "Cyber Week",
                                                                  "Black Friday Sale", "Black Friday Week")),
                          pr.choice((15, 20, 25, 30, 40))))
        for start, end, name, pct in plans:
            days = []
            d = start
            while d <= end:
                days.append(d)
                d += dt.timedelta(days=1)
            if any(x in sale_days or x in self.campaign_days for x in days):
                continue
            title = sf.sale_title(name, pct)
            for x in days:
                self.campaign_days[x] = (pct, title)
        # product promotions: each month some products (popular ones more often) on an automatic discount
        self.promo_days = {}
        regular = [(p, w) for p, w in zip(self.products, self.product_weights) if p.kind == "regular"]
        if not regular or not sf.promo_per_month:
            return
        cum = list(accumulate(w for _, w in regular))
        month = dt.date(HISTORY_START.year, HISTORY_START.month, 1)
        end_all = HISTORY_START + dt.timedelta(days=HISTORY_DAYS)
        while month <= end_all:
            nxt = dt.date(month.year + (month.month == 12), month.month % 12 + 1, 1)
            k = max(0, int(round(sf.promo_per_month * pr.uniform(0.5, 1.5))))
            for _ in range(k):
                prod = pr.choices([p for p, _ in regular], cum_weights=cum)[0]
                pct = pr.choice((10, 15, 15, 20, 20, 25, 30))
                item = prod.title if pr.random() < 0.6 else (prod.product_type or prod.title)
                title = pr.choice(sf.promo_form).format(item=item, pct=pct)
                first = month + dt.timedelta(days=pr.randint(0, 20))
                last = min(nxt - dt.timedelta(days=1), first + dt.timedelta(days=pr.randint(2, 14)))
                d = first
                while d <= last:
                    self.promo_days.setdefault(d, {}).setdefault(prod.id, (title, pct))
                    d += dt.timedelta(days=1)
            month = nxt

    def campaign_at(self, t: dt.datetime):
        return self.campaign_days.get(self.local(t).date())

    def promos_at(self, t: dt.datetime) -> dict:
        return self.promo_days.get(self.local(t).date(), {})

    def spread(self, lines, index, total, line_level=False):
        """Allocate a discount across lines by their value: an order-level code (order_alloc), or an automatic
        discount on those lines (line_level: it lowers their discounted total)."""
        base = sum(l.discounted_total for l in lines)
        if base <= 0:
            return
        left = total
        for i, l in enumerate(lines):
            share = left if i == len(lines) - 1 else cents(total * l.discounted_total / base)
            share = min(share, l.discounted_total)
            (l.line_alloc if line_level else l.order_alloc).append((index, share))
            left = cents(left - share)

    def zero_out(self, order: Order, code: str | None, title: str | None = None):
        """A 100% discount over every line: the order costs nothing."""
        title = None if code else (title or self.surface.manual_titles[0].format(pct=100))
        app = DiscountApp(len(order.apps), "ACROSS", "ALL", "LINE_ITEM", code, title, None, 100.0)
        order.apps.append(app)
        for l in order.lines:
            l.order_alloc.append((app.index, cents(l.original_total - l.line_discount)))

    def jurisdiction(self, state: str, country: str | None = None):
        """The tax components on a delivery: none abroad or in a state where the store does not collect; else the
        state tax and the local taxes of the place it goes to (a county, often a city, sometimes a district)."""
        country = country or self.cfg.country
        if country != self.cfg.country:
            return [], False  # an export: no sales tax collected
        if country == "CA":
            comps, ship_taxable, _ = PROVINCES[state]
            return list(comps), ship_taxable
        rate, ship_taxable, locals_, _ = STATES[state]
        if self.nexus is not None and state not in self.nexus:
            return [], False
        comps = []
        if rate > 0:
            r3 = self.r3
            comps.append((f"{state} State Tax", rate))
            j = jurisdictions(state, rate)
            if j:
                counties, cum, p_city, p_district = j
                county = r3.choices(counties, cum_weights=cum)[0]
                comps.append((county[0], county[1]))
                if r3.random() < p_city:
                    comps.append(r3.choices(county[3], cum_weights=county[4])[0])
                if r3.random() < p_district:
                    comps.append(r3.choice(county[5]))
            elif locals_ and r3.random() < 0.7:
                comps.append(r3.choice(locals_))
        return comps, ship_taxable

    def tax_line(self, line: Line, comps):
        line.tax_lines = [TaxLine(title, rate, cents(line.net * rate)) for title, rate in comps] if line.taxable else []

    def _ship_title(self, kind: str) -> str:
        titles = self.surface.ship_titles.get(kind) or self.surface.ship_titles["standard"]
        if len(titles) == 1:
            return titles[0]
        return self.r3.choices(titles, cum_weights=zipf_cum(len(titles), 1.0))[0]

    def set_shipping(self, order: Order):
        """The order's shipping line, from this store's rates: flat prices, or carrier-calculated prices that depend
        on the parcel; free over the store's threshold; its own rate titles."""
        if not order.shippable() or order.kind in ("pos", "partner"):
            return
        sf, r3 = self.surface, self.r3
        sub = sum(l.net for l in order.lines if l.requires_shipping)
        units = sum(l.qty for l in order.lines if l.requires_shipping)

        def price(kind):
            if sf.calculated:
                base, per, step = sf.calc
                x = base + per * min(max(0, units - 1), 5) + step * r3.randint(0, sf.zones - 1)
                if kind == "express":
                    x = x * sf.express_mult + 4.0
                elif kind == "intl":
                    x = x * sf.intl_mult + 8.0
                return cents(x)
            if kind == "express":
                return r3.choice(sf.express_prices)
            if kind == "intl":
                return r3.choice(sf.intl_prices)
            return r3.choice(sf.flat_prices)

        if order.kind in ("replacement", "exchange", "seeding"):
            kind, cost = ("staff" if r3.random() < 0.4 else "standard"), 0.0
        elif order.ship_country != self.cfg.country:
            kind, cost = "intl", price("intl")
        elif r3.random() < sf.p_express:
            kind, cost = "express", price("express")
        elif sub >= self.cfg.free_ship_over or sf.free_all:
            kind, cost = "free", 0.0
        elif order.kind == "subscription" and "subscription" in sf.ship_titles and r3.random() < 0.7:
            kind, cost = "subscription", (price("standard") if r3.random() < 0.5 else 0.0)
        elif sf.near_share and r3.random() < sf.near_share:
            kind, cost = "near", price("standard")
        else:
            kind, cost = "standard", price("standard")
        title = self._ship_title(kind).replace("${t}", f"${int(self.cfg.free_ship_over)}")
        order.shipping_title, order.shipping_code, order.shipping_price = title, sf.ship_code(title, kind), cost
        if order.truth.pop("pending_ship_discount", False):
            order.shipping_discount = order.shipping_price

    def price_order(self, order: Order):
        comps, ship_taxable = self.jurisdiction(order.ship_state, order.ship_country) if order.ship_state else ([], False)
        if order.tax_exempt:
            comps = []
        order.truth["tax_comps"] = comps
        order.truth["ship_taxable"] = ship_taxable
        for l in order.lines:
            self.tax_line(l, comps)
        if ship_taxable and order.shipping_net > 0:
            order.shipping_tax_lines = [TaxLine(title, rate, cents(order.shipping_net * rate)) for title, rate in comps]
        fee = self.delivery_fee(order)
        if fee:
            order.shipping_tax_lines = list(order.shipping_tax_lines) + [fee]

    def delivery_fee(self, order: Order):
        """A state retail delivery fee, charged on a delivery with taxable goods and recorded as an order-level tax
        line beside the shipping tax (refunded only with the shipping)."""
        if not self.cfg.rdf or order.tax_exempt or order.ship_country != "US" or order.ship_state not in DELIVERY_FEES:
            return None
        if self.nexus is not None and order.ship_state not in self.nexus:
            return None
        if order.kind in ("replacement", "exchange", "seeding", "pos", "partner"):
            return None
        title, before, after, minimum = DELIVERY_FEES[order.ship_state]
        taxable = sum(l.net for l in order.lines if l.taxable and l.requires_shipping)
        if taxable <= 0 or taxable < minimum:
            return None
        fee = after if self.local(order.processed_at).date() >= dt.date(2026, 7, 1) else before
        return TaxLine(title, 0.0, fee)

    def add_protection(self, order: Order):
        if self.cfg.p_protection and order.kind == "web" and self.r.random() < self.cfg.p_protection:
            sub = sum(l.net for l in order.lines if l.requires_shipping)
            price = max(0.98, cents(round(sub * 0.03 / 0.25) * 0.25 - 0.02))
            vid, vtitle, vsku, _ = self.protection.variants[0]
            order.lines.append(self.new_line(self.protection, (vid, vtitle, vsku, price), 1, unit=price))

    def new_order(self, t: dt.datetime, kind: str, customer: Customer | None, created_at=None,
                  source: str | None = None) -> Order:
        self.number += 1
        if kind in ("pos", "wholesale", "partner"):
            country, state, presentment = self.cfg.country, self.pick_state(), None
        else:
            country, state, presentment = self.pick_destination()
        order = Order(self._id("O"), self.number, created_at or t, t, kind, customer, state, state)
        order.export_at = self.export_at
        order.name_fmt = self.surface.name_fmt
        order.ship_country, order.presentment_currency = country, presentment
        if kind == "web":
            order.source = "web"
        elif kind == "subscription":
            order.source = "subscription_contract_checkout_one"
        elif kind in ("replacement", "wholesale", "phone", "seeding"):
            order.source = "shopify_draft_order"
        elif kind == "exchange":
            order.source = self.cfg.returns_app
        elif kind == "imported":
            order.source = self.cfg.importer_app
        elif kind == "partner":
            order.source = self.cfg.b2b_app
        elif kind == "tiktok":
            order.source = self.cfg.marketplace_app
        elif kind == "pos":
            order.source = "pos"
            order.ship_state = None
        elif kind == "test":
            order.source = "web"
            order.test = True
        if source:
            order.source = source
        self.orders.append(order)
        return order

    # ------------------------------------------------------------ payments

    def processor(self) -> str:
        """The gateway an online payment goes through: the store's card processor, or a wallet or BNPL it offers."""
        return self.r.choices(self.cfg.processors, cum_weights=self.processor_cum)[0][0]

    def manual_gateway(self, purpose: str = "") -> str:
        """One of this store's hand-recorded payment methods; the name says nothing about whether money came in."""
        names = self.cfg.manual_gateways
        if purpose == "replacement" and self.cfg.replacement_gateway != "manual":
            return self.cfg.replacement_gateway
        if len(names) > 1 and purpose in ("wholesale", "web") and self.r.random() < 0.7:
            return names[1]
        return names[0]

    def pay(self, order: Order, t: dt.datetime, amount: float | None = None):
        cfg, r = self.cfg, self.r
        amount = order.total_price if amount is None else amount
        if amount <= 0:
            return
        if order.test:
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "bogus", amount, t, t, real_money=False))
            return
        if order.kind == "pos":
            gw = "cash" if cfg.pos_cash and r.random() < 0.35 else "shopify_payments"
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", gw, amount, t, t))
            return
        if order.kind == "tiktok":
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", order.truth.get("channel_gateway", "TikTok Shop"),
                                  amount, order.created_at, t))
            return
        if order.kind == "phone":
            if order.truth.get("typed"):  # card taken over the phone on a terminal, recorded by hand: real money
                at = t + dt.timedelta(minutes=r.uniform(2, 40))
                order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway("phone"), amount, at, at))
                self.add_note(order, self.voice.staff_note("phone_payment"))
                self.tag(order, "phone")
            else:  # an invoice the customer paid online by card
                at = t + dt.timedelta(hours=r.uniform(0.2, 48))
                if at < self.export_at:
                    order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shopify_payments", amount, at, at))
            return
        if order.truth.get("app_typed"):  # the app records the partner's payment by hand
            at = t + dt.timedelta(minutes=r.uniform(0, 30))
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway(), amount, at, at))
            return
        if order.truth.get("pay_later_typed"):  # paid by bank transfer or similar, marked paid by hand later
            at = t + dt.timedelta(hours=r.uniform(2, 96))
            if at < self.export_at:
                order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway("web"), amount, at, at))
            return
        rest = amount
        if order.truth.get("shop_cash"):  # Shop Cash spent in the shopping app, usually beside a card
            r2 = self.r2
            sc = rest if r2.random() < 0.1 else cents(min(rest, r2.choice(SHOP_CASH_AMOUNTS)))
            if r2.random() < 0.85:
                auth = Txn(self._id("T"), "AUTHORIZATION", "SUCCESS", "shop_cash", sc, t, t)
                at = t + dt.timedelta(seconds=r2.uniform(1, 6))
                order.txns += [auth, Txn(self._id("T"), "CAPTURE", "SUCCESS", "shop_cash", sc, at, at, parent=auth)]
            else:
                order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shop_cash", sc, t, t))
            rest = cents(rest - sc)
            if r2.random() < 0.4:
                self.tag(order, "shop_cash")
            if rest <= 0:
                return
        if order.kind == "web" and r.random() < cfg.p_giftcard_pay:
            gc = min(rest, float(r.choice([10, 25, 50, 100])))
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "gift_card", cents(gc), t, t))
            rest = cents(rest - gc)
        if rest <= 0:
            return
        gw = self.processor() if order.kind == "web" else ("paypal" if r.random() < 0.1 else "shopify_payments")
        sf, r3 = self.surface, self.r3
        if gw == "shopify_payments" and order.kind in ("web", "subscription"):
            # build 3: a third-party processor on app-made orders, part of the web checkout, or orders abroad
            app_made = order.source not in ("web", SHOP_APP_SOURCE, "subscription_contract_checkout_one")
            alt = sf.alt_gateway(r3, app_made, order.ship_country != cfg.country)
            if alt:
                gw = alt
        manual_auth = cfg.capture == "manual" and gw == "shopify_payments" and order.kind in ("web", "subscription") \
            and not order.truth.get("shop_cash")
        auth_capture = not manual_auth and cfg.capture == "auto" and r3.random() < sf.p_auth_capture
        if r3.random() < sf.p_fail_pay:  # declined first (the customer tried again, once or twice)
            for k in range(1 + (r3.random() < 0.22) + (r3.random() < 0.06)):
                at = t - dt.timedelta(seconds=r3.uniform(20, 300) * (k + 1))
                order.txns.append(Txn(self._id("T"), "AUTHORIZATION" if (manual_auth or auth_capture) else "SALE",
                                      "FAILURE", gw, rest, at, at, error_code=sf.decline_code(r3, gw)))
        if auth_capture:  # an approval captured a few seconds later, at checkout
            auth = Txn(self._id("T"), "AUTHORIZATION", "SUCCESS", gw, rest, t, t)
            at = t + dt.timedelta(seconds=r3.uniform(1, 9))
            order.txns += [auth, Txn(self._id("T"), "CAPTURE", "SUCCESS", gw, rest, at, at, parent=auth)]
            return
        if manual_auth:  # the shopping app's card leg is captured at checkout
            order.txns.append(Txn(self._id("T"), "AUTHORIZATION", "SUCCESS", gw, rest, t, t))
            order.truth["auth"] = True
            # of real lapsed approvals still open, 1,391 display AUTHORIZED and 161 EXPIRED (base rates, mechanism 2)
            order.stale_shows_authorized = self.r2.random() < 0.9
            if r.random() < cfg.p_lapse and not order.truth.get("shop_cash"):
                order.truth["lapse_plan"] = r.choices([k for k, _ in LAPSE_OUTCOMES], [p for _, p in LAPSE_OUTCOMES])[0]
        else:
            order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", gw, rest, t, t))

    def capture(self, order: Order, t: dt.datetime):
        """Capture open card approvals at fulfillment time. Approvals older than AUTH_DAYS fail as expired."""
        for auth in order.open_auths():
            if t - auth.created_at <= dt.timedelta(days=AUTH_DAYS):
                order.txns.append(Txn(self._id("T"), "CAPTURE", "SUCCESS", auth.gateway, auth.amount, t, t, parent=auth))
                continue
            order.txns.append(Txn(self._id("T"), "CAPTURE", "FAILURE", auth.gateway, auth.amount, t, t,
                                  error_code=self.surface.capture_fail_code, parent=auth))
            order.truth["expired_capture"] = True
            plan = order.truth.get("lapse_plan")
            if plan not in ("repaid", "typed", "shipped_unpaid"):
                plan = self.r.choices([k for k, _ in LAPSE_SHIPPED], [p for _, p in LAPSE_SHIPPED])[0]
            if plan == "repaid":  # staff invoiced the customer, who paid again by card
                later = t + dt.timedelta(hours=self.r.uniform(6, 80))
                if later < self.export_at:
                    order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shopify_payments", auth.amount, later, later))
            elif plan == "typed":  # staff typed a payment by hand to clear the order: no money came in
                later = t + dt.timedelta(hours=self.r.uniform(1, 30))
                if later < self.export_at:
                    order.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway(), auth.amount, later, later,
                                          real_money=False, after_expiry=True))
                    order.truth["manual_after_expiry"] = True
            else:  # left unpaid: the checkout part of the order was never collected
                order.truth["checkout_unpaid"] = True

    # ------------------------------------------------------------ fulfillment

    def business_days_after(self, t: dt.datetime, days: float) -> dt.datetime:
        local = self.local(t)
        d = local.date()
        whole = int(days)
        if local.hour >= 14:  # orders after 2 pm local go into the next day's work
            whole += 1
        added = 0
        while added < whole:
            d += dt.timedelta(days=1)
            if d.weekday() < 5:
                added += 1
        while d.weekday() >= 5:
            d += dt.timedelta(days=1)
        return self.at_local(d, self.r.uniform(9.5, 17.0))

    def next_work_time(self, t: dt.datetime) -> dt.datetime:
        """t if the warehouse is working then (Monday to Friday 8:00-18:00, Saturday mornings at some stores),
        otherwise early in its next working window."""
        if self.cfg.always_open:
            return t
        local = self.local(t)
        d, h = local.date(), local.hour + local.minute / 60

        def open_day(day):
            return day.weekday() < 5 or (day.weekday() == 5 and self.cfg.saturday)

        close = 13.0 if d.weekday() == 5 else 18.0
        if open_day(d) and 8.0 <= h < close:
            return t
        if not (open_day(d) and h < 8.0):
            d += dt.timedelta(days=1)
            while not open_day(d):
                d += dt.timedelta(days=1)
        return self.at_local(d, 8.0 + self.r.uniform(0.0, 2.5))

    def ship_time(self, t: dt.datetime) -> dt.datetime:
        scale = 1.0 if self.cfg.always_open else SHIP_LAG_SCALE
        lag = self.r.lognormvariate(math.log(max(0.05, self.cfg.ship_lag_hours) * scale), 0.75)
        return self.next_work_time(t + dt.timedelta(hours=lag))

    def transit_days(self) -> float:
        """Days from the carrier's first scan to delivery, around this store's own median."""
        sf = self.surface
        return min(15.0, max(0.4, sf.transit_median * math.exp(sf.transit_sigma * N01.inv_cdf(
            min(max(self.r3.random(), 1e-6), 1 - 1e-6)))))

    def scanned_status(self, f: Fulfillment, delivered: dt.datetime | None):
        """Display status, delivery time and last update of a parcel a carrier took, as the records stand at the
        export: delivered; out for delivery, an attempted delivery or in transit; a failed delivery."""
        sf, r3, now = self.surface, self.r3, self.export_at
        if delivered is None:  # a delivery that failed (returned to the sender): taken, never delivered
            f.delivered_at = None
            f.display_status = sf.failure(r3) if f.in_transit_at + dt.timedelta(days=2) <= now else "IN_TRANSIT"
            f.updated_at = min(now, f.in_transit_at + dt.timedelta(days=r3.uniform(1.5, 4)))
        elif delivered <= now:
            f.delivered_at, f.display_status, f.updated_at = delivered, "DELIVERED", delivered
        elif f.in_transit_at <= now:
            left = (delivered - now).total_seconds() / 86400
            f.delivered_at = None
            if left <= 1.0 and r3.random() < sf.p_ofd:
                f.display_status = "OUT_FOR_DELIVERY"
                f.updated_at = max(f.in_transit_at, now - dt.timedelta(hours=r3.uniform(0.5, 12)))
            elif left <= 2.5 and r3.random() < sf.p_attempted:
                f.display_status = "ATTEMPTED_DELIVERY"
                f.updated_at = max(f.in_transit_at, now - dt.timedelta(hours=r3.uniform(1, 30)))
            else:
                f.display_status, f.updated_at = "IN_TRANSIT", f.in_transit_at
        else:
            f.display_status, f.delivered_at, f.in_transit_at = sf.unscanned(r3), None, None
            f.updated_at = f.created_at

    def parcel(self, order: Order, lines, created: dt.datetime, scanned=True, force_untaken=False) -> Fulfillment:
        """A label for the lines. scanned: a carrier takes the parcel. On a carrier that never reports scans the
        parcel is taken (unless force_untaken: a label printed for an order called off before pickup) and no scan is
        ever recorded. A store now and then voids a label and prints another (a cancelled fulfillment), and some
        fulfillments carry no tracking at all (marked as sent by staff): no carrier ever records those either."""
        sf, r3 = self.surface, self.r3
        company = self.r.choices([c for c, _ in self.carriers], cum_weights=self.carrier_cum)[0]
        if order.ship_country != self.cfg.country and sf.abroad_carriers and r3.random() < 0.6 \
                and company != self.dead_carrier:
            company = r3.choice(sf.abroad_carriers)  # a parcel abroad on the store's international partner
        if scanned and not force_untaken and r3.random() < sf.p_void:
            vt = max(order.created_at + dt.timedelta(minutes=1), created - dt.timedelta(minutes=r3.uniform(3, 180)))
            void = Fulfillment(self._id("F"), vt, [], status="CANCELLED", display_status=sf.void_status,
                               company=company, tracking_ids=[self._id("TRK")], really_shipped=False,
                               updated_at=min(created, vt + dt.timedelta(minutes=r3.uniform(1, 90))))
            order.fulfillments.append(void)
        if scanned and not force_untaken and r3.random() < sf.p_untracked:
            f = Fulfillment(self._id("F"), created, lines, company=None, tracking_ids=[],
                            display_status=sf.untracked(r3), feed=False, updated_at=created)
            f.shipped_at = created + dt.timedelta(hours=r3.uniform(2, 30))
            f.true_delivered = f.shipped_at + dt.timedelta(days=self.transit_days())
            order.fulfillments.append(f)
            return f
        f = Fulfillment(self._id("F"), created, lines, company=company, tracking_ids=[self._id("TRK")])
        # Build 3: parcels a carrier took although no event ever reaches the store: on a carrier that never reports,
        # on one that reports only some parcels, during a feed outage, or one parcel whose tracking never synced
        silent = None
        if self.dead_carrier is not None and company == self.dead_carrier:
            silent = "no_feed"
        elif company == self.mixed_carrier and r3.random() < self.p_mixed_silent:
            silent = "mixed"
        elif company in sf.abroad_carriers and order.ship_country != self.cfg.country \
                and r3.random() < ABROAD_SILENT.get(company, 0.02):
            silent = "abroad"  # a partner abroad whose tracking reaches the store for only some parcels
        elif self.in_outage(company, created, margin_days=0.0 if scanned else 2.0):
            silent = "outage"
        elif scanned and not force_untaken and self.cfg.p_glitch and r3.random() < self.cfg.p_glitch:
            silent = "unsynced"
        if silent:
            r2 = self.r2
            f.feed = False
            f.display_status = r2.choice(["FULFILLED", "FULFILLED", "CONFIRMED", "LABEL_PRINTED"]) \
                if silent == "no_feed" else sf.unscanned(r3)
            if silent == "no_feed" and r3.random() < 0.5:
                f.display_status = sf.unscanned(r3)
            f.updated_at = created
            order.truth.setdefault("silent", []).append(silent)
            if force_untaken:
                f.really_shipped = False
            else:  # truth only: the carrier took it and delivered it, and reported neither
                f.shipped_at = created + dt.timedelta(hours=r2.uniform(2, 20))
                f.true_delivered = f.shipped_at + dt.timedelta(days=r2.uniform(1.2, 5.5))
        elif scanned:
            f.in_transit_at = created + dt.timedelta(hours=self.r.uniform(2, 20))
            f.shipped_at = f.in_transit_at
            self.r.uniform(1.2, 5.5)  # (the stream's draws stay put)
            delivered = f.in_transit_at + dt.timedelta(days=self.transit_days())
            if r3.random() < sf.p_estimate:
                f.estimated_at = f.in_transit_at + dt.timedelta(days=round(sf.transit_median + r3.uniform(0.5, 2.0)))
            if r3.random() < sf.p_delivery_failure:
                delivered = None
                order.truth["delivery_failed"] = True
            self.scanned_status(f, delivered)
        else:
            f.display_status, f.really_shipped, f.updated_at = sf.unscanned(r3), False, created
        order.fulfillments.append(f)
        return f

    def same_parcel(self, order: Order, lines, first: Fulfillment, created: dt.datetime) -> Fulfillment:
        """More lines of the same parcel recorded as a second fulfillment, minutes later, under the same label."""
        f = Fulfillment(self._id("F"), created, lines, company=first.company, tracking_ids=list(first.tracking_ids),
                        in_transit_at=first.in_transit_at, delivered_at=first.delivered_at,
                        estimated_at=first.estimated_at, display_status=first.display_status,
                        really_shipped=first.really_shipped, shipped_at=first.shipped_at,
                        updated_at=max(created, first.updated_at or created), feed=first.feed,
                        true_delivered=first.true_delivered)
        order.fulfillments.append(f)
        return f

    def fulfil(self, order: Order):
        cfg, r = self.cfg, self.r
        if order.cancelled_at:
            return
        ship_lines = [l for l in order.shippable() if order.refunded_qty(l) < l.qty]
        plan = order.truth.get("lapse_plan")
        if not ship_lines:
            if cfg.capture == "manual" and order.truth.get("auth") and plan is None:
                self.capture(order, order.processed_at + dt.timedelta(minutes=r.uniform(20, 300)))
            return
        if plan in ("stuck", "cancelled"):  # never shipped: the card approval is left to lapse
            return
        when = self.ship_time(order.processed_at)
        if plan:  # made to order, or held: ships after the card approval has lapsed
            when = self.next_work_time(when + dt.timedelta(days=r.uniform(8, 20)))
        earliest = max(order.created_at, order.processed_at) + dt.timedelta(minutes=r.uniform(30, 240))
        if when < earliest:
            when = earliest
        edits = [l.added_at for l in order.lines if l.added == "edit" and l.added_at]
        if edits and when < max(edits):
            when = max(edits) + dt.timedelta(hours=r.uniform(1, 20))
        if cfg.capture == "manual" and order.truth.get("auth") and plan is None:
            auths = order.open_auths()
            if auths and when - auths[0].created_at > dt.timedelta(days=6):
                # a slow order: staff capture the payment before the approval lapses, and ship later
                at = auths[0].created_at + dt.timedelta(days=r.uniform(3, 6))
                if at < self.export_at:
                    self.capture(order, at)
        if when > self.export_at:
            return
        backorder = []
        if len(ship_lines) > 1 and r.random() < cfg.p_split:
            backorder = [ship_lines[-1]]
            ship_lines = ship_lines[:-1]
        if any(l.added == "post_purchase" and order.truth.get("pp_declined") for l in ship_lines):
            ship_lines = [l for l in ship_lines if not (l.added == "post_purchase" and order.truth.get("pp_declined"))]
        first_lines = [(l, l.qty - order.refunded_qty(l)) for l in ship_lines]
        first_lines = [(l, q) for l, q in first_lines if q > 0]
        if not first_lines:
            return
        # build 3: only a one-parcel order (no backorder, no second parcel) has a label no carrier collects, so the
        # items sent again are plainly that parcel's
        never = order.kind in ("web", "subscription") and not backorder and r.random() < cfg.p_unscanned
        relabel = never and r.random() < cfg.p_relabel
        if never and (when > self.export_at - dt.timedelta(days=21) or order.customer is None):
            # Build 3: a label no carrier collects always leaves a trace before the export (printed again, or the items
            # sent again); a recent one has not yet, and a guest's cannot be resent, so neither is drawn
            never = relabel = False
        captured_now = cfg.capture == "manual" and bool(order.truth.get("auth"))
        if captured_now:
            self.capture(order, when)
        first_lines = self.refund_out_of_stock(order, first_lines, when, after_label=captured_now)
        if not first_lines:
            return
        split = None
        units = sum(q for _, q in first_lines)
        if not never and units > 1 and r.random() < cfg.p_multi_parcel:
            if len(first_lines) > 1:
                k = r.randint(1, len(first_lines) - 1)
                first_lines, split = first_lines[:k], first_lines[k:]
            else:  # one line, its units in two parcels
                (line, q), = first_lines
                k = r.randint(1, q - 1)
                first_lines, split = [(line, k)], [(line, q - k)]
        f = self.parcel(order, first_lines, when, scanned=not never)
        if not f.feed:  # the carrier took it; it never reports a scan, so there is no relabel either
            never = relabel = False
        if split:
            if r.random() < 0.5:  # one parcel, recorded as two fulfillments
                self.same_parcel(order, split, f, when + dt.timedelta(minutes=r.uniform(1, 50)))
            else:  # a second parcel from another location, the same day or the next
                second = self.next_work_time(when + dt.timedelta(hours=r.uniform(0.5, 30)))
                if second < self.export_at:
                    self.parcel(order, split, second)
        if relabel:
            # the first label was never scanned; staff printed a new one days later on the same fulfillment
            scan = when + dt.timedelta(days=r.uniform(2, 7))
            if scan < self.export_at:
                f.tracking_ids = [self._id("TRK")]
                f.in_transit_at = f.shipped_at = scan
                r.uniform(1.2, 5.5)  # (the stream's draws stay put)
                f.really_shipped = True
                self.scanned_status(f, scan + dt.timedelta(days=self.transit_days()))
                order.truth["relabelled"] = True
            never = False
        if never:
            order.truth["never_scanned"] = True
        order.truth["first_parcel"] = f
        if backorder:
            order.truth["backorder"] = backorder
            later = self.business_days_after(when, r.uniform(3, 15))
            ff_at = None
            if r.random() < cfg.p_false_fulfil:  # a tracking app's overnight sweep, days after the first parcel
                ff_day = self.local(when).date() + dt.timedelta(days=r.randint(1, 10))
                ff_at = self.at_local(ff_day, r.uniform(1.0, 4.0))
            if ff_at and when < ff_at < later and ff_at < self.export_at and f.in_transit_at is not None \
                    and f.in_transit_at < ff_at:
                # the app marked the waiting lines as sent in the parcel that had already left without them (build 3:
                # only after a carrier event reached the store, which the app copies onto the new fulfillment)
                fake = Fulfillment(self._id("F"), ff_at, [(l, l.qty) for l in backorder], company=f.company,
                                   tracking_ids=list(f.tracking_ids), in_transit_at=f.in_transit_at,
                                   delivered_at=f.delivered_at, estimated_at=f.estimated_at,
                                   display_status=f.display_status, really_shipped=False, updated_at=ff_at,
                                   feed=f.feed)
                order.fulfillments.append(fake)
                order.truth["false_fulfilled"] = backorder
                if r.random() < 0.6:
                    self.tag(order, "backorder")
                if r.random() < 0.45:
                    rt = ff_at + dt.timedelta(days=r.uniform(8, 30))
                    if rt < self.export_at:
                        self.refund_lines(order, [(l, l.qty) for l in backorder], rt, "never_shipped",
                                          kind="never_shipped", restock="NO_RESTOCK", allow_fail=False)
            elif later < self.export_at:
                self.parcel(order, [(l, l.qty) for l in backorder], later)
        if never:
            self.reship_after_lost_label(order, f)

    def refund_out_of_stock(self, order: Order, first_lines, when: dt.datetime, after_label: bool = False):
        """A line out of stock: refunded before it was sent (usually before the label, now and then while the parcel
        is moving), on an order whose other lines ship. Returns the lines left for the parcel. after_label: the card
        was captured when the label was made, so the refund follows it."""
        cfg, r2 = self.cfg, self.r2
        units = sum(q for _, q in first_lines)
        if not cfg.p_oos_refund or units < 2 or r2.random() >= cfg.p_oos_refund:
            return first_lines
        if order.open_auths() or not any(x.real_money for x in order.ok_txns(("SALE", "CAPTURE"))):
            return first_lines
        if len(first_lines) >= 2:  # a whole line out of stock
            line, qty = r2.choice(first_lines[1:])
        else:  # some of one line's units
            line, q = first_lines[0]
            qty = r2.randint(1, q - 1)
        before = r2.random() < 0.7 and not after_label
        if before:
            t = order.processed_at + (when - order.processed_at) * r2.uniform(0.3, 0.95)
        else:
            t = when + dt.timedelta(hours=r2.uniform(2, 60))
        if t >= self.export_at:
            return first_lines
        self.refund_lines(order, [(line, qty)], t, "never_shipped", kind="never_shipped",
                          restock="CANCEL" if before else "NO_RESTOCK")
        order.truth.setdefault("oos_refunded", []).append(line)
        out = [(l, q - qty if l is line else q) for l, q in first_lines]
        return [(l, q) for l, q in out if q > 0]

    @property
    def p_reship(self) -> float:
        """Chance a label that was never scanned is followed by a replacement order: within the store's measured
        rate of replacement orders, which also covers parcels lost or damaged in transit."""
        never = self.cfg.p_unscanned * (1 - self.cfg.p_relabel)
        return min(1.0, self.cfg.p_replacement / never) if never > 0 else 0.0

    def reship_after_lost_label(self, order: Order, f: Fulfillment):
        """A label no carrier collected: the items are sent again on a free replacement order (build 3: always, within
        the store's replacement budget, which make_config keeps the never-collected rate inside); where no
        replacement can be made, the label is printed again and that one is collected."""
        self.r.random()  # (the stream's draws stay put)
        when = f.created_at + dt.timedelta(days=self.r.uniform(4, 9))
        if when > self.export_at:
            return
        if self.make_replacement(order, when, reason="label", lines=f.lines) is None:
            scan = min(self.export_at - dt.timedelta(hours=1), when)
            f.tracking_ids = [self._id("TRK")]
            f.in_transit_at = f.shipped_at = scan
            f.really_shipped = True
            self.scanned_status(f, scan + dt.timedelta(days=self.transit_days()))
            order.truth["never_scanned"] = False
            order.truth["relabelled"] = True

    # ------------------------------------------------------------ refunds

    def refund_lines(self, order: Order, items, t: dt.datetime, note_kind: str | None, kind="return", restock="RETURN",
                     to_credit=False, fee=0.0, shipping=False, allow_fail=True, note: str | None = None):
        """A refund record for the given (line, qty) items. note_kind: what the store would write on it (a kind for
        texts.StoreVoice.refund_note); the note itself appears at the store's measured rate."""
        rlines = []
        for line, qty in items:
            if qty <= 0:
                continue
            sub = cents(line.net * qty / line.qty)
            tax = cents(line.tax * qty / line.qty)
            rlines.append(RefundLine(line, qty, sub, tax, restock))
        if not rlines:
            return None
        if note is None and kind != "exchange":
            note = self.refund_note(note_kind, amount=fee or None)
        ref = Refund(self._id("R"), t, note or None, rlines, kind=kind)
        if shipping and not order.truth.get("shipping_refunded"):
            ref.shipping, ref.shipping_tax = order.shipping_net, order.shipping_tax
            order.truth["shipping_refunded"] = True
        value = cents(sum(rl.subtotal + rl.tax for rl in rlines) + ref.shipping + ref.shipping_tax - fee)
        came_in = sum(x.amount for x in order.ok_txns(("SALE", "CAPTURE")) if x.real_money)
        went_back = sum(x.amount for x in order.ok_txns(("REFUND",)))
        value = cents(min(value, came_in - went_back))
        order.refunds.append(ref)
        self.log_return(ref)
        if kind == "exchange" or value <= 0:
            return ref
        # pay back through the gateways that took the money, last first (Shop Cash in proportion)
        legs = [("shopify_store_credit", value)] if to_credit else self.refund_legs(order, value)
        failed = allow_fail and not to_credit and self.r.random() < self.cfg.p_failed_refund
        if failed:
            for gateway, amount in legs:
                ref.txns.append(Txn(self._id("T"), "REFUND", "FAILURE", gateway, amount, t, t,
                                    error_code=self.surface.refund_fail_code(self.r3)))
            order.truth.setdefault("failed_refunds", []).append(ref)
            if self.r.random() < 0.25:  # retried later as an amount-only refund (a quarter of real failed refunds)
                rt = t + dt.timedelta(days=self.r.uniform(1, 6))
                if rt < self.export_at:
                    retry = Refund(self._id("R"), rt, self.refund_note("retry"), [], kind="retry")
                    for gateway, amount in legs:
                        retry.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", gateway, amount, rt, rt))
                    order.refunds.append(retry)
                    order.txns.extend(retry.txns)
                    ref.retried = retry  # type: ignore[attr-defined]
        else:
            for gateway, amount in legs:
                ref.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", gateway, amount, t, t))
        order.txns.extend(ref.txns)
        return ref

    def refund_legs(self, order: Order, value: float):
        """[(gateway, amount)] a refund of value goes back through: the last gateway that took real money, or, on an
        order paid partly with Shop Cash, Shop Cash and that gateway in proportion to what each took."""
        paid = [x for x in order.ok_txns(("SALE", "CAPTURE")) if x.real_money]
        if not paid:
            return [("shopify_payments", value)]
        sc_in = sum(x.amount for x in paid if x.gateway == "shop_cash")
        others = [x for x in paid if x.gateway != "shop_cash"]
        if sc_in <= 0 or not others:
            return [(paid[-1].gateway, value)]
        total = sum(x.amount for x in paid)
        sc_back = sum(x.amount for x in order.ok_txns(("REFUND",)) if x.gateway == "shop_cash")
        room_sc = cents(sc_in - sc_back)
        room_other = cents(total - sc_in - (order.refunded - sc_back))
        if room_other <= 0:
            return [("shop_cash", value)]
        if room_sc <= 0:
            return [(others[-1].gateway, value)]
        part = min(room_sc, cents(value * sc_in / total))
        rest = cents(value - part)
        if rest > room_other:
            rest, part = room_other, cents(value - room_other)
        return [(g, a) for g, a in (("shop_cash", part), (others[-1].gateway, rest)) if a > 0]

    def log_return(self, ref: Refund):
        """At stores that log returns, a refund after delivery goes through a platform return: closed (RETURNED) or,
        now and then, left open once the refund is paid. Goods kept or lost go through it like goods sent back."""
        cfg, r2 = self.cfg, self.r2
        if not cfg.return_logging or ref.kind not in ("return", "kept", "lost", "exchange"):
            return
        if r2.random() >= cfg.p_log:
            return
        if ref.kind == "return" and r2.random() < cfg.p_return_open:
            ref.logged = r2.choice(["IN_PROGRESS", "IN_PROGRESS", "RETURN_REQUESTED"])
        else:
            ref.logged = "RETURNED"

    def maybe_return(self, order: Order):
        cfg, r = self.cfg, self.r
        if not any(x.real_money for x in order.ok_txns(("SALE", "CAPTURE"))):
            return
        delivered = [f for f in order.fulfillments if f.status == "SUCCESS" and f.really_shipped and self.got_at(f)]
        if not delivered or r.random() >= cfg.p_return:
            return
        f = r.choice(delivered)
        got = self.got_at(f)
        t = got + dt.timedelta(days=r.uniform(4, 30))
        if t > self.export_at:
            return
        items = [(l, q) for l, q in f.lines if l.product and l.product.kind == "regular"]
        if not items:
            return
        if len(items) > 1 and r.random() < 0.25:  # most returns send back the whole parcel
            items = r.sample(items, r.randint(1, len(items) - 1))
        items = [(l, q - order.refunded_qty(l)) for l, q in items]
        items = [(l, q) for l, q in items if q > 0]
        if not items:
            return
        if (cfg.returns_portal or cfg.p_staff_exchange) and order.customer and order.kind == "web" \
                and r.random() < cfg.p_exchange:
            self.exchange(order, items[:1], t)
            return
        credit = cfg.returns_portal and r.random() < cfg.p_store_credit
        if credit and cfg.p_app_shop_now and r.random() < cfg.p_app_shop_now:
            self.shop_now(order, items, t)
            return
        fee = cfg.return_fee if (cfg.returns_portal and not credit and cfg.return_fee) else 0.0
        kept = r.random() < cfg.p_kept
        r2 = self.r2
        if kept:  # damaged, faulty or wrong: refunded soon after delivery, and the customer keeps it
            t = got + dt.timedelta(days=r2.uniform(0.3, 10))
            if t > self.export_at:
                return
            line, q = r2.choice(items)
            self.refund_lines(order, [(line, q if q == 1 or r2.random() < 0.6 else r2.randint(1, q))], t, "kept",
                              kind="kept", restock="NO_RESTOCK" if r2.random() < 0.7 else "RETURN",
                              shipping=r2.random() < 0.4)
            return
        note_kind = "return_fee" if fee else ("store_credit" if credit else
                                              ("damaged" if r2.random() < 0.12 else "return"))
        note = None
        sf, r3 = self.surface, self.r3
        # build 3: everything on the order came back; some stores then refund the original shipping too
        back = {l.id: q for l, q in items}
        whole = all(order.refunded_qty(l) + back.get(l.id, 0) >= l.qty for l in order.lines
                    if l.product and l.product.kind == "regular")
        ship_back = whole and not fee and sf.refund_ship_on_full_return and order.shipping_net > 0 \
            and not order.truth.get("shipping_refunded")
        partial = bool(fee) or not whole or (order.shipping_net > 0 and not ship_back) or any(
            l.net > 0 and not (l.product and l.product.kind == "regular") and order.refunded_qty(l) < l.qty
            for l in order.lines)
        if note_kind != "damaged":
            # the store's returns flow writes its own note on the refunds it makes; staff add theirs on the rest
            p_flow, p_staff = sf.p_return_note, cfg.p_refund_note
            if r3.random() < p_flow:
                value = sum(cents((l.net + l.tax) * q / l.qty) for l, q in items) - fee
                k = 1 + sum(1 for x in order.refunds if x.kind == "return")
                note = sf.return_platform_note(k, value, credit, cfg.currency)
            elif p_flow >= p_staff or r3.random() >= (p_staff - p_flow) / max(1e-9, (1.0 - p_flow) * p_staff):
                note = ""  # no note on this one: the store's noted share stays at its rate
            else:
                note = self.refund_note(note_kind, amount=fee or None) or ""
            if note and partial and r3.random() < sf.p_partial_word:
                # a refund that leaves the order partly refunded, noted as such
                note = r3.choice(sf.partial_notes) if r3.random() < 0.5 else f"{note} - partial refund"
        self.refund_lines(order, items, t, note_kind, to_credit=credit, fee=fee,
                          restock="RETURN" if r2.random() < 0.85 else "NO_RESTOCK", note=note, shipping=ship_back)

    def got_at(self, f: Fulfillment):
        """When the customer really got the parcel (as of the export), whatever its carrier recorded."""
        t = f.delivered_at or f.true_delivered
        return t if t is not None and t <= self.export_at else None

    def shop_now(self, order: Order, items, t: dt.datetime):
        """The customer took store credit for a return and spent it at once on something new through the returns app:
        a refund to store credit on the original order, and a new order from the app paid with that credit."""
        if t + dt.timedelta(minutes=20) >= self.export_at:  # the app's new order would come after the export
            return
        ref = self.refund_lines(order, items, t, "store_credit", to_credit=True)
        if ref is None or ref.amount <= 0:
            return
        new = self.new_order(t + dt.timedelta(minutes=self.r.uniform(1, 20)), "web", order.customer)
        new.source = self.cfg.returns_app
        new.ship_state = new.bill_state = order.ship_state
        new.ship_country, new.presentment_currency = order.ship_country, order.presentment_currency
        p = self.r.choice(self.regular)
        new.lines.append(self.new_line(p, self.r.choice(p.variants), 1))
        self.set_shipping(new)
        self.price_order(new)
        credit = min(ref.amount, new.total_price)
        at = new.created_at + dt.timedelta(seconds=30)
        new.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shopify_store_credit", cents(credit), at, at))
        rest = cents(new.total_price - credit)
        if rest > 0:
            new.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shopify_payments", rest, at, at))
        new.truth["money"] = new.total_price
        self.add_tags(new, new.created_at)
        self.fulfil(new)

    def exchange(self, order: Order, items, t: dt.datetime):
        cfg, r = self.cfg, self.r
        if t + dt.timedelta(minutes=30) >= self.export_at:  # the exchange order would come after the export
            return
        line, qty = items[0]
        # The refund record of a swap moves no money. Its note mentions the exchange only at stores whose returns app
        # or staff write that (real refund records naming an exchange: 10 per 1,000).
        note = self.voice.refund_note("exchange", require=True) if r.random() < cfg.p_exchange_note else None
        ref = self.refund_lines(order, [(line, qty)], t, None, kind="exchange", note=note)
        if ref is None:
            return
        new = self.new_order(t + dt.timedelta(minutes=r.uniform(1, 30)), "exchange", order.customer)
        new.ship_state = new.bill_state = order.ship_state
        new.ship_country, new.presentment_currency = order.ship_country, order.presentment_currency
        staff = not cfg.returns_portal or (cfg.p_staff_exchange and r.random() < cfg.p_staff_exchange)
        if staff:
            new.source = "shopify_draft_order"  # staff made the exchange order by hand
            self.add_note(new, self.voice.staff_note("exchange_staff", ref=REF), order)
        product = line.product
        variant = r.choice(product.variants)
        nl = self.new_line(product, variant, qty, unit=line.unit)
        new.lines.append(nl)
        r.choice([r.randint(100000, 999999), r.randint(10000, 99999), None])  # (the stream's draws stay put)
        sf = self.surface
        self.zero_out(new, sf.exchange_code(self.r3),
                      sf.exchange_title or self.r3.choice(("Custom discount", "Discount", "100% off", "Manual discount")))
        self.tag(new, "exchange")
        self.add_tags(new, new.created_at)
        new.exchange_of = order
        self.set_shipping(new)
        self.price_order(new)
        new.truth["money"] = 0.0
        self.fulfil(new)

    def make_replacement(self, order: Order, t: dt.datetime, reason: str, lines=None) -> Order | None:
        """A free re-send of a parcel's goods (lines: the parcel's (line, qty); default all the order's goods)."""
        cfg, r, v = self.cfg, self.r, self.voice
        pairs = lines if lines else [(l, l.qty) for l in order.lines]
        items = [(l, q) for l, q in pairs if q > 0 and l.product and l.product.kind == "regular" and l.requires_shipping]
        if not items or not order.customer:
            return None
        repl = self.new_order(t, "replacement", order.customer)
        repl.ship_state = repl.bill_state = order.ship_state
        repl.ship_country, repl.presentment_currency = order.ship_country, order.presentment_currency
        for l, q in items:
            nl = self.new_line(l.product, (l.variant_id, l.variant_title, l.sku, l.unit), q, unit=l.unit)
            repl.lines.append(nl)
        self.set_shipping(repl)
        self.price_order(repl)
        repl.replacement_of = order
        self.add_tags(repl, t)
        zero = r.random() < cfg.p_zero_replacement
        named = cfg.replacement_gateway != "manual"  # the payment method's own name says it is a replacement
        # A typed payment that brought no money in: some record must say so (a note or a tag), or a careful reader
        # could not tell it from a genuine phone payment.
        need = not zero and not named
        sf, r3 = self.surface, self.r3
        if reason == "label":
            order.truth["resent_on"] = repl
            # Most stores note a reship only now and then, and seldom say the label never moved; a reship typed in
            # as paid always carries a note, or a careful reader could not tell it was free.
            if need or r3.random() < sf.p_reship_note:
                kind = "lost_label_reship" if r3.random() < sf.p_label_words else "replacement_original"
                self.add_note(order, v.staff_note(kind, ref=REF, require=True), repl)
            self.tag(repl, "reship")
        else:
            evidence = r.random()
            if evidence < 0.35:
                self.add_note(order, v.staff_note("replacement_original", ref=REF, require=need), repl)
            elif evidence < 0.75 or not self.tag(repl, "replacement"):
                why = reason if reason in ("lost", "damaged", "wrong") else None
                self.add_note(repl, v.staff_note("replacement_new", ref=REF, reason=why, require=need), order)
        if zero:
            # most stores send a free replacement as a $0 order (a 100% discount): no trap, and not a sale
            r.choice([0, 1, 2, 3])  # (the stream's draws stay put)
            self.zero_out(repl, r3.choice(sf.replacement_codes) if r3.random() < sf.p_replacement_code else None,
                          r3.choice(sf.replacement_titles))
            for l in repl.lines:
                l.tax_lines = []
            repl.shipping_tax_lines = []
        else:
            repl.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway("replacement"),
                                 repl.total_price, t, t, real_money=False))
        repl.truth["money"] = 0.0
        self.fulfil(repl)
        return repl

    # ------------------------------------------------------------ the simulation

    def daily_volume(self, day: dt.date) -> float:
        return self.cfg.orders_per_day * volume_shape(self.cfg, day)

    def pick_customer(self, t: dt.datetime) -> tuple[Customer | None, bool]:
        if self.r.random() < self.cfg.p_guest:
            return None, True
        if self.customers and self.r.random() < 0.28:
            return self.customers[int(self.r.random() * len(self.customers))], False
        c = Customer(self._id("C"))
        self.customers.append(c)
        return c, True

    def pick_kind(self, day: dt.date) -> str:
        x = self.r.random()
        for kind, edge in zip(self.kinds, self.kind_cum):
            if x < edge:
                if kind in ("tiktok", "sample") and day < self.cfg.marketplace_start:
                    return "web"
                return kind
        return "web"

    def schedule_renewal(self, plan: dict, customer: Customer, t0: dt.datetime, lines):
        due = t0 + dt.timedelta(days=30)
        plan.setdefault(self.local(due).date(), []).append((customer, t0, lines))

    def build(self):
        cfg, r = self.cfg, self.r
        day = HISTORY_START
        last = (self.export_at - dt.timedelta(days=1)).date()
        pending_imports = []
        renewals = {}  # local due day -> [(customer, last order time, plan lines)]
        while day <= last:
            n = self._poisson(self.daily_volume(day))
            for _ in range(n):
                hour = r.choices(range(24), cum_weights=self.hour_cum)[0]
                t = self.at_local(day, hour + r.random())
                if t >= self.export_at:
                    continue
                kind = self.pick_kind(day)
                if kind == "pos":
                    customer, new = None, True
                elif kind == "partner":
                    if not self.partners or (len(self.partners) < 6 and self.r2.random() < 0.08):
                        self.partners.append(Customer(self._id("C")))
                    customer, new = self.r2.choice(self.partners), False
                elif kind in ("wholesale", "b2b"):
                    customer, new = Customer(self._id("C")), True
                    self.customers.append(customer)
                else:
                    customer, new = self.pick_customer(t)
                if cfg.migrated_on and day < cfg.migrated_on:
                    pending_imports.append((t, kind, customer, new))
                    continue
                o = self.place(t, kind, customer, new)
                if o and o.customer and any(l.selling_plan for l in o.lines):
                    self.schedule_renewal(renewals, o.customer, t, [l for l in o.lines if l.selling_plan])
            if cfg.tests_per_day and not (cfg.migrated_on and day < cfg.migrated_on):
                for _ in range(self._poisson2(cfg.tests_per_day)):
                    local = dt.datetime(day.year, day.month, day.day, tzinfo=self.zone) + dt.timedelta(
                        hours=self.r2.uniform(8.0, 19.0))
                    t = local.astimezone(UTC)
                    if t < self.export_at:
                        self.staff_test(t)
            if cfg.migrated_on and day == cfg.migrated_on:
                self.import_history(pending_imports, day)
                pending_imports = []
            # the subscription app creates the day's renewals in one run, several in the same second
            sf = self.surface
            h = sf.renewal_hour
            run = dt.datetime(day.year, day.month, day.day, int(h), int((h % 1) * 60), int((h * 3600) % 60),
                              tzinfo=self.zone).astimezone(UTC)
            for i, (customer, t0, lines) in enumerate(renewals.pop(day, [])):
                due = run + dt.timedelta(seconds=i // sf.renewal_per_second)
                if r.random() < RENEWAL_KEEP and due < self.export_at:
                    o = self.new_order(due, "subscription", customer)
                    for l in lines:
                        o.lines.append(self.new_line(l.product, (l.variant_id, l.variant_title, l.sku, l.unit), l.qty,
                                                     unit=l.unit, selling_plan=l.selling_plan))
                    self.set_shipping(o)
                    self.price_order(o)
                    self.pay(o, due)
                    o.truth["money"] = o.total_price
                    if r.random() < 0.5:
                        self.tag(o, "subscription")
                    self.add_tags(o, due)
                    self.lifecycle(o)
                    self.schedule_renewal(renewals, customer, due, lines)
            day += dt.timedelta(days=1)
        # replacements for lost or damaged parcels (reships of labels never scanned are made in fulfil). Build 3: only
        # for a parcel with a carrier event, so that a parcel with none whose items were sent again is one that never
        # left (TAKEN_DEF), as the records show
        p_lost = max(0.0, cfg.p_replacement - cfg.p_unscanned * (1 - cfg.p_relabel) * self.p_reship)
        resent = set()
        for o in list(self.orders):
            if o.kind in ("web", "subscription") and not o.test and not o.cancelled_at and r.random() < p_lost:
                f = next((f for f in o.fulfillments if f.status == "SUCCESS" and f.really_shipped and f.shipped_at), None)
                if f and not all(g.in_transit_at is not None or g.delivered_at is not None
                                 for g in o.fulfillments if g.status == "SUCCESS"):
                    f = None  # an order with a parcel no event reached: never resent for loss or damage (TAKEN_DEF)
                if f:
                    t = f.shipped_at + dt.timedelta(days=r.uniform(6, 18))
                    if t < self.export_at:
                        parcel = [pair for g in o.fulfillments if g.status == "SUCCESS" and g.tracking_ids
                                  and g.tracking_ids == f.tracking_ids for pair in g.lines] or f.lines
                        self.make_replacement(o, t, reason=r.choices(["lost", "damaged", "wrong"], [0.5, 0.35, 0.15])[0],
                                              lines=parcel)
                        resent.add(o.id)
        # parcels lost in transit and refunded instead of resent
        if cfg.p_lost_refund:
            for o in list(self.orders):
                if o.kind in ("web", "subscription") and not o.test and not o.cancelled_at and not o.refunds \
                        and o.id not in resent and not o.truth.get("unflagged_test") and not o.truth.get("resent_on") \
                        and self.r2.random() < cfg.p_lost_refund:
                    self.refund_lost(o)
        # order numbers follow the time each order record was created, with the store's gaps (deleted orders)
        self.link_resends()
        self.orders.sort(key=lambda o: (o.created_at, o.id))
        number = 1000 + r.randint(0, 9000)
        q_more = (cfg.gap_mean - 1.0) / cfg.gap_mean
        for o in self.orders:
            if r.random() < cfg.gap_rate:
                number += 1
                while r.random() < q_more:
                    number += 1
            o.number = number
            number += 1
        # the platform's per-customer order count is the lifetime count today, and sometimes off: history the table
        # does not hold (above), merged or detached orders (below)
        self.count_extra = {}
        counts = Counter(o.customer.id for o in self.orders if o.customer and not o.test)
        multi = sum(1 for c in self.customers if counts.get(c.id, 0) >= 2) / max(1, len(self.customers))
        p_below = min(0.9, cfg.count_below / max(0.02, multi))
        for c in self.customers:
            n = counts.get(c.id, 0)
            if not n:
                continue
            if r.random() < cfg.count_above:
                self.count_extra[c.id] = r.choice([1, 1, 1, 2, 3, 4])
            elif n >= 2 and r.random() < p_below:
                self.count_extra[c.id] = -r.randint(1, n - 1)
        self.finish_truth()

    def link_resends(self):
        """Build 3: TAKEN_DEF reads a parcel with no tracking event whose goods were sent again as never taken, so every
        re-send of a label no carrier collected is plainly that order's: when it was typed in as paid, or the customer
        has another order with the same goods near it, a note on the re-send names the order it re-sent."""
        def names(note, other):
            parts = note if isinstance(note, list) else [note]
            return any(isinstance(x, tuple) and x[1] is other and ("{name}" in x[0] or "{num}" in x[0]) for x in parts)
        by = {}
        for o in self.orders:
            if o.customer:
                by.setdefault(o.customer.id, []).append(o)
        for repl in self.orders:
            orig = repl.replacement_of
            if orig is None or repl.kind != "replacement":
                continue
            if names(orig.note, repl) or names(repl.note, orig):
                continue
            label = orig.truth.get("resent_on") is repl
            goods = {l.variant_id for l in repl.lines}
            near = any(y is not orig and y is not repl and y.kind != "replacement"
                       and orig.processed_at - dt.timedelta(days=60) <= y.processed_at <= repl.created_at
                       and goods & {l.variant_id for l in y.lines} for y in by.get(orig.customer.id, []))
            if near or (label and repl.total_price > 0):
                text = self.voice.staff_note("replacement_new", ref=REF, require=True) or ""
                if "{name}" not in text and "{num}" not in text:
                    text = f"{text} - {REF}" if text else f"Re-send of {REF}"
                self.add_note(repl, text, orig)

    def _poisson2(self, lam: float) -> int:
        n, p, limit = 0, 1.0, math.exp(-lam)
        while True:
            p *= self.r2.random()
            if p <= limit:
                return n
            n += 1

    def _poisson(self, lam: float) -> int:
        n = 0
        while lam > 0:
            part = min(lam, 30.0)
            lam -= part
            p, limit = 1.0, math.exp(-part)
            while True:
                p *= self.r.random()
                if p <= limit:
                    break
                n += 1
        return n

    def place(self, t, kind, customer, new, created_at=None) -> Order | None:
        cfg, r = self.cfg, self.r
        source = None
        first_order = bool(customer) and customer.first_order_at is None
        if kind == "app_web":
            kind, source = "web", r.choice(cfg.app_sources)
        elif kind == "named_web":
            kind, source = "web", r.choice(cfg.named_sources)
        elif kind == "b2b":  # an order created by a partner or supplier app and paid by a typed payment
            source = cfg.b2b_app
            kind = "wholesale" if r.random() < 0.2 else "web"
        r2 = self.r2
        sf = self.surface
        placed = t
        if sf.sync_minutes and source is not None and source.isdigit() and created_at is None:
            # an app that creates orders in runs: every order of a run is created in the same second
            step = sf.sync_minutes * 60
            run = (int(t.timestamp()) // step + 1) * step + int(sf.renewal_hour * 60) % step
            if run < self.export_at.timestamp():
                t = dt.datetime.fromtimestamp(run, UTC)
        lagged = False
        if source is not None and source != SHOP_APP_SOURCE and kind in ("web", "wholesale") and created_at is None \
                and self.p_app_lag and self.r3.random() < self.p_app_lag:
            # build 3: the app records when the order was placed and creates it later (in its run, or minutes to
            # hours after)
            r3 = self.r3
            if t - placed > dt.timedelta(minutes=1):
                created_at, t = t, placed
            else:
                hours = r3.random() < sf.p_app_lag_hours
                lag = math.exp(r3.uniform(math.log(1.0), math.log(20.0))) if hours else \
                    math.exp(r3.uniform(math.log(1.5), math.log(55.0))) / 60.0
                created_at = min(t + dt.timedelta(hours=lag), self.export_at - dt.timedelta(minutes=5))
            lagged = created_at > t
        if kind == "partner":
            return self.place_partner(t, customer)
        if kind == "web" and source is None and cfg.p_gift_paid_ship and r2.random() < cfg.p_gift_paid_ship:
            return self.place_gift_paid_ship(t, customer, new, first_order)
        shop_cash = kind == "web" and source is None and cfg.p_shop_cash and r2.random() < cfg.p_shop_cash
        if shop_cash:
            source = SHOP_APP_SOURCE  # placed in the shopping app
        channel = None
        if kind in ("tiktok", "sample") and cfg.channels:
            channel = r.choices(cfg.channels, cum_weights=self.channel_cum)[0]
        if kind == "tiktok" and created_at is None and r.random() < cfg.p_late_sync:
            # marketplace orders reach the store when the channel syncs: usually hours, now and then days later
            lag = r.uniform(48, 1440) if r.random() < 0.01 else max(1.02, r.lognormvariate(math.log(2.5), 1.3))
            created_at = min(t + dt.timedelta(hours=lag), self.export_at - dt.timedelta(minutes=5))
        if kind in ("seeding", "sample", "gift_app"):
            zkind = kind
            src = {"seeding": None, "sample": channel[0] if channel else None, "gift_app": cfg.gift_app}[zkind]
            o = self.new_order(t, "seeding", customer, source=src)
            for p in r.sample(self.regular, min(len(self.regular), r.randint(1, 3))):
                o.lines.append(self.new_line(p, r.choice(p.variants), 1))
            if zkind == "seeding":  # product sent free to a creator or for PR: a $0 draft order
                self.zero_out(o, self.zero_seed_code if self.r3.random() < 0.7 else None, self.surface.gift_title)
                if r.random() < 0.5:
                    self.tag(o, "influencer")
            else:  # a creator sample from a marketplace, or a free gift from an app
                self.zero_out(o, None, self.surface.sample_title if zkind == "sample" else self.surface.gift_title)
                if r.random() < 0.4:
                    self.tag(o, "sample")
            self.set_shipping(o)
            self.price_order(o)
            o.truth["money"] = 0.0
            self.add_text(o, t, first_order)
            self.lifecycle(o)
            return o
        o = self.new_order(t, kind, customer, created_at=created_at, source=source or (channel[0] if channel else None))
        if channel:
            o.truth["channel_gateway"] = sf.channel_gateway(self.r3, channel[0], channel[1])
        if shop_cash:
            o.truth["shop_cash"] = True
        if cfg.ab_window and kind == "web" and cfg.ab_window[0] <= self.local(t).date() <= cfg.ab_window[1] \
                and r2.random() < cfg.p_ab_tag:
            o.tags.append(cfg.ab_window[2])  # a campaign's test cell: a real order
        if kind == "wholesale":
            o.tax_exempt, o.has_po = True, True
            for p in r.sample(self.regular, min(len(self.regular), r.randint(2, 5))):
                v = r.choice(p.variants)
                o.lines.append(self.new_line(p, v, r.randint(2, 12), unit=cents(v[3] * 0.5)))
            if r.random() < 0.7:
                self.tag(o, "wholesale")
            if source is None:
                self.add_note(o, self.voice.staff_note("wholesale"))
        else:
            self.pick_items(o, t)
        if not o.lines:
            self.orders.remove(o)
            return None
        if customer and customer.first_order_at is None:
            customer.first_order_at = t
        self.add_text(o, t, first_order)
        self.apply_discounts(o, t, new)
        if o.source == "shopify_draft_order" and self.r3.random() < self.surface.p_manual_discount:
            self.manual_discount(o)
        if kind != "wholesale":
            self.add_protection(o)
        self.set_shipping(o)
        self.price_order(o)
        if kind == "phone":
            o.truth["typed"] = r.random() < cfg.p_typed_draft
        if kind == "web" and o.source == "web" and r.random() < cfg.p_web_typed:
            o.truth["pay_later_typed"] = True
        if kind == "web" and source == cfg.b2b_app:
            o.truth["app_typed"] = True
        if kind == "wholesale":
            typed = source is not None or r.random() < cfg.p_typed_draft
            # build 3: staff mark a wholesale draft paid when they complete it; a few stores sell on payment terms
            # (real packs show almost no orders awaiting payment: p90 0.01% of orders)
            pt = t + dt.timedelta(days=r.uniform(0, 2) if source else
                                  (r.uniform(8, 35) if self.surface.wholesale_terms else r.uniform(0.0, 0.04)))
            if pt < self.export_at:
                o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway("wholesale") if typed else "shopify_payments",
                                  o.total_price, pt, pt))
        else:
            self.pay(o, t)
        if lagged:  # the app records the payment along with the order it creates
            for x in o.txns:
                if x.created_at < o.created_at:
                    x.created_at = o.created_at
        if kind == "web" and o.source == "web" and cfg.p_postpurchase and r.random() < cfg.p_postpurchase \
                and o.ok_txns(("SALE", "AUTHORIZATION")):
            self.post_purchase(o, t)
        if kind in ("web", "phone") and r.random() < cfg.p_edit_add and o.ok_txns(("SALE", "AUTHORIZATION")):
            self.edit_add(o, t)
        if r.random() < cfg.p_edit_plain:
            o.edited = True  # an edit that left the lines as they are now (a variant or quantity swapped back)
        o.truth["money"] = None
        self.lifecycle(o)
        return o

    def place_partner(self, t: dt.datetime, customer: Customer | None) -> Order | None:
        """A retail partner's order from its ordering app, at partner prices, created as paid with no payment on it:
        the partner pays on invoice."""
        r2 = self.r2
        o = self.new_order(t, "partner", customer)
        o.tax_exempt, o.has_po = True, r2.random() < 0.8
        for p in r2.sample(self.regular, min(len(self.regular), r2.randint(1, 4))):
            v = r2.choice(p.variants)
            o.lines.append(self.new_line(p, v, r2.randint(1, 6), unit=cents(v[3] * self.cfg.partner_price)))
        if customer and customer.first_order_at is None:
            customer.first_order_at = t
        self.add_tags(o, t)
        if r2.random() < 0.5:
            self.tag(o, "wholesale")
        if r2.random() < 0.3:
            self.tag(o, "invoiced")
        self.price_order(o)
        o.status_paid = True
        o.truth["invoiced"] = True
        o.truth["money"] = o.total_price
        self.lifecycle(o)
        return o

    def place_gift_paid_ship(self, t: dt.datetime, customer: Customer | None, new: bool, first_order: bool):
        """Product given free (a creator or PR gift on a 100% discount) while the customer pays real money for the
        shipping."""
        r2 = self.r2
        o = self.new_order(t, "web", customer, source="shopify_draft_order" if r2.random() < 0.6 else None)
        for p in r2.sample(self.regular, min(len(self.regular), r2.randint(1, 3))):
            o.lines.append(self.new_line(p, r2.choice(p.variants), 1))
        if customer and customer.first_order_at is None:
            customer.first_order_at = t
        self.add_text(o, t, first_order)
        self.zero_out(o, self.zero_seed_code if r2.random() < 0.6 else None, self.surface.gift_title)
        self.set_shipping(o)
        if o.shipping_price <= 0:
            title = self.surface.ship_titles["standard"][0]
            o.shipping_title, o.shipping_code = title, self.surface.ship_code(title, "standard")
            o.shipping_price = r2.choice([5.95, 6.95, 7.95, 9.95])
        self.price_order(o)
        if r2.random() < 0.4:
            self.tag(o, "influencer")
        o.truth["gift_paid_ship"] = True
        self.pay(o, t)
        o.truth["money"] = None
        self.lifecycle(o)
        return o

    def staff_test(self, t: dt.datetime):
        """An order staff placed to try the store, without the test flag. Its notes, tags, code or product say it is
        a test; it may be paid by a real card (refunded or not), typed in, put on the test gateway, left unpaid, $0
        on a test code, cancelled, or even shipped to the office."""
        r2, v = self.r2, self.voice
        lex = self.surface.test_lexicon
        codes, titles, tags, _ = TEST_LEXICONS[lex]
        if self.staff_customer is None:
            self.staff_customer = Customer(self._id("C"))
        roll = r2.random()
        customer = self.staff_customer if roll < 0.65 else (None if roll < 0.8 else Customer(self._id("C")))
        o = self.new_order(t, "web", customer, source="shopify_draft_order" if r2.random() < 0.45 else "web")
        o.truth["unflagged_test"] = True
        marked = False
        if r2.random() < 0.35:
            if self.test_product is None:
                price = r2.choice([0.01, 1.0, 1.0, 5.0])
                ptype = {"test": "Test", "qa": "QA", "internal": "Internal", "dummy": ""}[lex]
                self.test_product = Product(self._id("P"), r2.choice(titles), ptype, self.vendor,
                                            [(self._id("V"), self.surface.default_variant_title or "Default Title",
                                              f"{(ptype or 'CHK')[:4].upper()}-001", price)], taxable=False)
            o.lines.append(self.new_line(self.test_product, self.test_product.variants[0], 1))
            marked = True
        else:
            for p in r2.sample(self.regular, min(len(self.regular), r2.randint(1, 2))):
                o.lines.append(self.new_line(p, r2.choice(p.variants), 1))
        if r2.random() < 0.3:
            self.zero_out(o, r2.choice(TEST_LEXICONS[self.surface.test_lexicon][0]))
            marked = True
        if r2.random() < 0.45:
            tag = (v.tag("test") if lex == "test" else None) or r2.choice(tags)
            if tag not in o.tags:
                o.tags.append(tag)
            marked = True
        if r2.random() < 0.65 or not marked:
            self.add_note(o, v.test_note())
        self.set_shipping(o)
        self.price_order(o)
        total, at = o.total_price, t + dt.timedelta(minutes=r2.uniform(0.5, 5))
        refunded = cancelled = False
        if total > 0:
            x = r2.random()
            if x < 0.45:  # a real card (a staff member's), refunded the same day or kept
                o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "shopify_payments", total, at, at))
                if r2.random() < 0.45:
                    rt = at + dt.timedelta(minutes=r2.uniform(5, 360))
                    if rt < self.export_at:
                        self.refund_lines(o, [(l, l.qty) for l in o.lines], rt, "test", kind="test_refund",
                                          restock="CANCEL", shipping=True, allow_fail=False)
                        refunded = True
            elif x < 0.6:  # the test gateway, without the test flag
                o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", "bogus", total, at, at, real_money=False))
            elif x < 0.78:  # typed in by hand
                o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.manual_gateway(), total, at, at,
                                  real_money=False))
        if not refunded and r2.random() < 0.25:
            self.cancel(o)
            cancelled = o.cancelled_at is not None
            if cancelled:
                o.cancel_reason = "OTHER"
        if not refunded and not cancelled and r2.random() < 0.35:
            self.fulfil(o)  # shipped to the office
        o.truth["money"] = 0.0

    def edit_add(self, o: Order, t: dt.datetime):
        """The customer called to add an item; staff edited the order and charged it separately."""
        p = self.r.choice(self.regular)
        at = t + dt.timedelta(hours=self.r.uniform(1, 6))
        line = self.new_line(p, self.r.choice(p.variants), 1, added="edit", added_at=at)
        o.lines.append(line)
        self.tax_line(line, o.truth.get("tax_comps") or [])
        o.edited = True
        amount = cents(line.net + line.tax)
        gw = next((x.gateway for x in o.txns if x.status == "SUCCESS"
                   and x.gateway not in ("gift_card", "shop_cash", "shopify_store_credit")), "shopify_payments")
        o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", gw, amount, at + dt.timedelta(minutes=3), at + dt.timedelta(minutes=3)))

    def adjust_price(self, o: Order):
        """A price adjustment: money back for a later sale price, with nothing returned."""
        paid = [x for x in o.ok_txns(("SALE", "CAPTURE")) if x.real_money and x.gateway not in ("gift_card",)]
        sub = sum(l.net for l in o.lines if l.product and l.product.kind == "regular")
        if not paid or sub <= 0:
            return
        t = o.processed_at + dt.timedelta(days=self.r.uniform(3, 14))
        if t >= self.export_at:
            return
        amount = cents(min(sub * self.r.choice([0.1, 0.15, 0.2]), sum(x.amount for x in paid) - o.refunded))
        if amount <= 0:
            return
        ref = Refund(self._id("R"), t, self.refund_note("adjustment", amount=amount), [], kind="adjustment")
        if any(x.gateway == "shop_cash" for x in paid):
            for gateway, part in self.refund_legs(o, amount):
                ref.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", gateway, part, t, t))
        else:
            ref.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", paid[-1].gateway, amount, t, t))
        o.refunds.append(ref)
        o.txns.extend(ref.txns)

    def post_purchase(self, o: Order, t: dt.datetime):
        p = self.r.choice(self.regular)
        v = self.r.choice(p.variants)
        at = t + dt.timedelta(seconds=self.r.uniform(25, 160))
        line = self.new_line(p, v, 1, added="post_purchase", added_at=at)
        idx = len(o.apps)
        pct = self.r.choice([10, 15, 20])
        o.apps.append(DiscountApp(idx, "EACH", "EXPLICIT", "LINE_ITEM", None, self.surface.pp_title.format(pct=pct), None,
                                  float(pct)))
        line.line_alloc.append((idx, cents(line.original_total * pct / 100)))
        o.lines.append(line)
        o.edited = True  # the platform records an accepted offer as an order edit
        comps = o.truth.get("tax_comps") or []
        self.tax_line(line, comps)
        amount = cents(line.net + line.tax)
        gw = next((x.gateway for x in o.txns if x.status == "SUCCESS" and x.gateway not in ("gift_card",)), "shopify_payments")
        declined = self.r.random() < self.cfg.p_postpurchase_decline
        o.txns.append(Txn(self._id("T"), "SALE", "FAILURE" if declined else "SUCCESS", gw, amount, at, at,
                          error_code=self.surface.decline_code(self.r3, gw) if declined else None))
        o.truth["post_purchase"] = line
        if declined:
            o.truth["pp_declined"] = True
            rt = at + dt.timedelta(minutes=self.r.uniform(5, 90))
            ref = Refund(self._id("R"), rt, None, [RefundLine(line, 1, line.net, line.tax, "CANCEL")], kind="removal")
            o.refunds.append(ref)

    def lifecycle(self, o: Order):
        if o.test:
            return
        if o.kind in ("pos",):
            f = Fulfillment(self._id("F"), o.processed_at + dt.timedelta(seconds=5), [(l, l.qty) for l in o.shippable()],
                            display_status="FULFILLED", company=None, tracking_ids=[], shipped_at=o.processed_at,
                            updated_at=o.processed_at)
            if f.lines:
                o.fulfillments.append(f)
            return
        if o.truth.get("lapse_plan") == "cancelled":
            self.cancel(o, after_lapse=True)
            return
        if o.kind in ("web", "tiktok", "subscription") and self.r.random() < self.cfg.p_cancel:
            self.cancel(o)
            return
        cfg, r2 = self.cfg, self.r2
        if o.kind in ("web", "subscription") and cfg.p_cancel_refund and r2.random() < cfg.p_cancel_refund \
                and not o.truth.get("unflagged_test") and self.cancel_by_refund(o):
            return
        self.fulfil(o)
        if o.truth.get("unflagged_test"):
            return
        if o.kind in ("web", "subscription", "tiktok", "phone") and not o.truth.get("gift_paid_ship"):
            self.maybe_return(o)
        if o.kind == "web" and self.r.random() < self.cfg.p_adjust:
            self.adjust_price(o)
        if o.kind in ("web", "subscription") and cfg.p_ship_refund and r2.random() < cfg.p_ship_refund:
            self.refund_shipping(o)

    def cancel(self, o: Order, after_lapse: bool = False):
        if after_lapse:  # cancelled once the card approval had lapsed; a lapsed approval is not voided
            t = o.processed_at + dt.timedelta(days=self.r.uniform(8, 30))
        else:
            t = o.processed_at + dt.timedelta(hours=self.r.uniform(0.2, 20))
        if t > self.export_at:
            return
        o.cancelled_at = t
        o.cancel_reason = self.r.choice(["CUSTOMER", "CUSTOMER", "FRAUD", "INVENTORY"])
        if self.r.random() < 0.25:
            self.tag(o, "cancelled")
        voided = 0.0
        if not after_lapse:
            for auth in o.open_auths():
                o.txns.append(Txn(self._id("T"), "VOID", "SUCCESS", auth.gateway, auth.amount, t, t, parent=auth))
                voided += auth.amount
        items = [(l, l.qty - o.refunded_qty(l)) for l in o.lines]
        sf = self.surface
        note = sf.cancel_note if sf.cancel_note and self.r3.random() < sf.p_cancel_note else self.refund_note("cancel")
        ref = Refund(self._id("R"), t, note,
                     [RefundLine(l, q, cents(l.net * q / l.qty), cents(l.tax * q / l.qty), "CANCEL")
                      for l, q in items if q > 0], kind="cancel")
        ref.shipping, ref.shipping_tax = o.shipping_net, o.shipping_tax
        o.truth["shipping_refunded"] = True
        for x in o.ok_txns(("SALE", "CAPTURE")):  # captures: Shop Cash taken at checkout
            ref.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", x.gateway, x.amount, t, t))
        if voided and not ref.txns and self.cfg.void_shows_amount:
            # the record of a cancelled approval shows the voided amount, although no money moved
            ref.shown_amount = cents(voided)
        o.refunds.append(ref)
        o.txns.extend(ref.txns)

    def cancel_by_refund(self, o: Order) -> bool:
        """An order called off before anything was sent, recorded only as a full refund: no cancel flag, reason or
        tag. Half the time a label was printed first and no carrier ever took it."""
        r2 = self.r2
        if o.open_auths() or not any(x.real_money for x in o.ok_txns(("SALE", "CAPTURE"))):
            return False
        t = o.processed_at + dt.timedelta(hours=min(120.0, r2.lognormvariate(math.log(8.0), 1.0)))
        if t >= self.export_at:
            return False
        restock = "CANCEL"
        lines = [(l, l.qty) for l in o.shippable() if l.qty]
        if lines and r2.random() < 0.5:
            # a label was printed first; when the order was called off the store voided it (build 3: a cancelled
            # fulfillment, so the records show it never went; it no longer stands as a label nobody collected)
            lt = o.processed_at + (t - o.processed_at) * r2.uniform(0.2, 0.9)
            sf = self.surface
            company = self.r.choices([c for c, _ in self.carriers], cum_weights=self.carrier_cum)[0]
            o.fulfillments.append(Fulfillment(self._id("F"), lt, [], status="CANCELLED", display_status=sf.void_status,
                                              company=company, tracking_ids=[self._id("TRK")], really_shipped=False,
                                              updated_at=t))
            restock = "NO_RESTOCK" if r2.random() < 0.7 else "RETURN"
        ref = self.refund_lines(o, [(l, l.qty) for l in o.lines], t, "cancel", kind="cancel_refund",
                                restock=restock, shipping=r2.random() < 0.85,
                                note=self.refund_note("cancel", reason_words=False) or "")
        if ref is None:
            return False
        o.truth["cancel_refund"] = True
        return True

    def refund_shipping(self, o: Order):
        """Shipping alone refunded (a late or slow delivery, an upgrade not met), with the tax and fees on it."""
        r2 = self.r2
        if o.shipping_net <= 0 or o.truth.get("shipping_refunded"):
            return
        f = next((f for f in o.fulfillments if f.status == "SUCCESS" and f.really_shipped and f.shipped_at), None)
        if f is None:
            return
        t = f.shipped_at + dt.timedelta(days=r2.uniform(2, 12))
        paid = sum(x.amount for x in o.ok_txns(("SALE", "CAPTURE")) if x.real_money)
        value = cents(min(o.shipping_net + o.shipping_tax, paid - o.refunded))
        if t >= self.export_at or value <= 0:
            return
        ref = Refund(self._id("R"), t, self.refund_note("shipping"), [], shipping=o.shipping_net,
                     shipping_tax=o.shipping_tax, kind="shipping")
        for gateway, amount in self.refund_legs(o, value):
            ref.txns.append(Txn(self._id("T"), "REFUND", "SUCCESS", gateway, amount, t, t))
        o.refunds.append(ref)
        o.txns.extend(ref.txns)
        o.truth["shipping_refunded"] = True

    def refund_lost(self, o: Order) -> bool:
        """A parcel the carrier took that never arrived, refunded instead of resent. Most such parcels stop at their
        in-transit scan; the rest show delivered (left at the door and taken)."""
        r2 = self.r2
        f = next((f for f in o.fulfillments if f.status == "SUCCESS" and f.really_shipped and f.feed
                  and f.in_transit_at), None)
        if f is None:
            return False
        t = f.in_transit_at + dt.timedelta(days=r2.uniform(6, 20))
        items = [(l, q) for l, q in f.lines if q > 0 and o.refunded_qty(l) < l.qty]
        if t >= self.export_at or not items:
            return False
        if f.delivered_at and r2.random() < 0.6:
            for g in o.fulfillments:
                if g.tracking_ids == f.tracking_ids:
                    g.delivered_at, g.display_status, g.updated_at = None, "IN_TRANSIT", g.in_transit_at
        ref = self.refund_lines(o, items, t, "lost", kind="lost", restock="NO_RESTOCK",
                                shipping=len(o.fulfillments) == 1)
        return ref is not None

    def import_history(self, pending, day: dt.date):
        """Orders from the old platform, brought across on the migration day: created now, processed then."""
        base = self.at_local(day, 2.0)
        for i, (t, kind, customer, new) in enumerate(sorted(pending, key=lambda x: x[0])):
            created = base + dt.timedelta(seconds=2 * i)
            o = self.new_order(t, "imported", customer, created_at=created)
            self.pick_items(o, t)
            if not o.lines:
                self.orders.remove(o)
                continue
            if customer and customer.first_order_at is None:
                customer.first_order_at = t
            self.apply_discounts(o, t, new)
            self.set_shipping(o)
            self.price_order(o)
            o.txns.append(Txn(self._id("T"), "SALE", "SUCCESS", self.r.choices(self.import_gateways, self.import_gateway_weights)[0],
                              o.total_price, created, t))
            self.add_tags(o, t)
            if self.import_tag:
                o.tags.append(self.import_tag)
            company = self.r.choices([c for c, _ in self.carriers], cum_weights=self.carrier_cum)[0]
            ship_t = self.business_days_after(t, 1.0)
            f = Fulfillment(self._id("F"), created, [(l, l.qty) for l in o.shippable()], display_status="FULFILLED",
                            company=company, tracking_ids=[self._id("TRK")], shipped_at=ship_t, updated_at=created)
            if self.r.random() < self.cfg.p_imported_scanned and company != self.dead_carrier:
                # the import tool carried the carrier's history across
                f.in_transit_at = ship_t
                f.delivered_at = ship_t + dt.timedelta(days=self.r.uniform(1.2, 5.5))
                f.display_status = "DELIVERED"
            elif company == self.dead_carrier:
                f.feed = False
            if f.lines:
                o.fulfillments.append(f)
            o.truth["money"] = o.total_price

    def finish_truth(self):
        """Money really collected and refunded per order, and which lines really left in a parcel."""
        for o in self.orders:
            # Keys count a recorded payment as money unless the records show otherwise (free replacements carry
            # notes or tags; a payment typed after a lapsed approval carries nothing, so it counts).
            money_in = cents(sum(t.amount for t in o.ok_txns(("SALE", "CAPTURE"))
                                 if (t.real_money or t.after_expiry) and t.gateway != "bogus"))
            if o.truth.get("invoiced"):  # the partner pays on invoice, outside the store's payment records
                money_in = cents(o.total_price)
            money_out = cents(sum(t.amount for t in o.ok_txns(("REFUND",)) if t.gateway not in CREDIT_GATEWAYS))
            credit_out = cents(sum(t.amount for t in o.ok_txns(("REFUND",)) if t.gateway in CREDIT_GATEWAYS))
            o.truth["money_in"] = money_in
            o.truth["money_out"] = money_out
            o.truth["credit_out"] = credit_out
            o.truth["paid"] = money_in > 0 or (o.total_price == 0 and o.kind == "exchange")
            shipped = {}
            for f in o.fulfillments:
                if f.status == "SUCCESS" and f.really_shipped and f.shipped_at:
                    for l, q in f.lines:
                        shipped.setdefault(l.id, []).append((f.shipped_at, q))
            o.truth["shipped"] = shipped


def describe(world: World) -> str:
    c = world.cfg
    bits = [f"{world.desc} in {'Canada' if c.country == 'CA' else 'the US'}, on {TIMEZONES[c.tz]} time, selling in {c.currency}"]
    if c.migrated_on:
        bits.append(f"moved to this platform on {c.migrated_on:%B %-d, %Y} and imported its order history")
    if c.returns_portal:
        bits.append("runs returns through a portal" + (f" that keeps a ${c.return_fee:.2f} fee on refunds to card" if c.return_fee else ""))
    if c.capture == "manual":
        bits.append("authorizes cards at checkout and captures them when orders ship")
    return "Synthetic store: " + "; ".join(bits) + "."

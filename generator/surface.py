"""A store's surface: the platform and app vocabulary its records carry, and the habits that make one store's records
look unlike another's. Build 2 of OperatorBench V1 (the tell audit the paper describes).

The tell audit found that build 1 still carried surface tells (generator strings such as a "Set piece" variant, an
"Exchange credit" title, a "Post-purchase offer" title, lost-label notes and the word "test"; three fulfillment
display statuses and three error codes where real packs show about eight and sixteen; refund notes never dominated by
one note; few discount, tax and shipping titles; no dominant tag) and that its stores were too alike. Everything here
is drawn per store, from its own random stream, so two stores never share one small vocabulary and every store has its
own dominant patterns, as real stores do: one returns-app or standard refund note, one app or workflow tag, one
checkout note, its own order-name format, shipping rates, promotion titles, code formats, tax jurisdictions, display
statuses and decline codes.

Targets are aggregates of real stores' records (p10, median and p90 per store, over orders created 1 September to
29 November 2026) and Mate's base-rate study. Vocabulary is invented:
app names are fictional, place names are synthetic, error codes and display statuses are the platform's public enums.
No real record, store name, merchant id or note is copied.

A Surface never draws from the World's streams: store-level choices come from its own stream (seeded by the store
seed), and per-order choices from the World's surface stream (World.r3), so the vocabulary never moves the mechanisms
the families count.
"""

from __future__ import annotations

import datetime as dt
import math
import random
import string
import zlib
from itertools import accumulate


# ---------------------------------------------------------------- helpers


def interp(u: float, points) -> float:
    """Piecewise-linear quantile function through [(q, value), ...] (held flat outside the first and last points)."""
    pts = sorted(points)
    if u <= pts[0][0]:
        return pts[0][1]
    for (q0, v0), (q1, v1) in zip(pts, pts[1:]):
        if u <= q1:
            return v0 + (v1 - v0) * (u - q0) / max(1e-12, q1 - q0)
    return pts[-1][1]


def log_interp(u: float, points) -> float:
    """interp() on the log scale (for counts and rates that spread over orders of magnitude)."""
    return math.exp(interp(u, [(q, math.log(max(v, 1e-9))) for q, v in points]))


def weighted(r: random.Random, pairs):
    items = [x for x, _ in pairs]
    return r.choices(items, [w for _, w in pairs])[0]


def zipf_cum(n: int, s: float):
    return list(accumulate(1.0 / (k + 1) ** s for k in range(n)))


def alnum(r: random.Random, n: int, alphabet: str = string.ascii_uppercase + string.digits) -> str:
    return "".join(r.choice(alphabet) for _ in range(n))


# Fictional app names: two parts, so a store's apps never share one small list.
_APP_A = ("Tally", "Brisk", "Cobalt", "Ferry", "Harbor", "Juniper", "Kettle", "Lumen", "Nimbus", "Orbit", "Pebble",
          "Quill", "Rally", "Sprout", "Tandem", "Umber", "Vesper", "Wren", "Yarrow", "Zephyr", "Alder", "Basalt",
          "Cinder", "Dapple", "Ember", "Fjord", "Garnet", "Hollow", "Inlet", "Jasper", "Kestrel", "Larch", "Mosaic",
          "Nettle", "Opal", "Prism", "Quartz", "Rowan", "Sable", "Thistle", "Verdant", "Willow", "Aster", "Birch")
_APP_B = {
    "returns": ("Returns", "Swap", "Backflow", "Exchange", "Return Desk", "Reverse", "RMA", "Boomerang", "Rebound"),
    "upsell": ("Upsell", "Offers", "Cart", "Checkout", "Boost", "Add-ons", "Funnel", "Plus", "Bump"),
    "loyalty": ("Rewards", "Points", "Perks", "Club", "Loyalty", "Stars"),
    "bundle": ("Bundles", "Kits", "Box Builder", "Sets", "Combos"),
    "ops": ("Sync", "Ops", "Flow", "Hub", "Bridge", "Desk", "Link", "Relay"),
    "promo": ("Promo", "Deals", "Discounts", "Pricing", "Sale"),
}


def app_name(r: random.Random, role: str) -> str:
    return f"{r.choice(_APP_A)} {r.choice(_APP_B[role])}"


# ---------------------------------------------------------------- order names

# (format, share of stores). Over a third of real stores mostly use a format other than '#1234'.
NAME_FORMATS = (("#{n}", 0.63), ("{n}", 0.05), ("#{p}{n}", 0.09), ("{p}{n}", 0.08), ("{p}-{n}", 0.06),
                ("#{n}{s}", 0.04), ("{p}{n}{s}", 0.05))


def _initials(vendor: str, r: random.Random) -> str:
    words = [w for w in vendor.replace(".", "").split() if w[:1].isalpha()]
    base = "".join(w[0] for w in words).upper()
    if len(base) < 2:
        base = (words[0][:3] if words else "ST").upper()
    if r.random() < 0.3:
        base = (words[0][:3] if words else base).upper()
    return base[:4]


# ---------------------------------------------------------------- fulfillment statuses and payment errors

# Shopify's public FulfillmentDisplayStatus values a store's records show for a label never scanned (on a carrier that
# does report scans) and for a fulfillment with no tracking at all.
UNSCANNED_STATUSES = (("LABEL_PRINTED", 0.36), ("CONFIRMED", 0.22), ("FULFILLED", 0.2), ("LABEL_PURCHASED", 0.12),
                      ("SUBMITTED", 0.1))
UNTRACKED_STATUSES = (("MARKED_AS_FULFILLED", 0.72), ("FULFILLED", 0.28))
VOID_STATUSES = (("CANCELED", 0.6), ("LABEL_VOIDED", 0.4))
FAILURE_STATUSES = (("FAILURE", 0.55), ("NOT_DELIVERED", 0.45))

# Shopify's public TransactionErrorCode values, with design weights for card payments. Each store reweights them and
# keeps its own subset (real packs show 9-20 distinct codes in three months, median 16).
DECLINE_CODES = (("CARD_DECLINED", 30), ("PROCESSING_ERROR", 9), ("INCORRECT_CVC", 8), ("INCORRECT_ZIP", 6),
                 ("EXPIRED_CARD", 6), ("INCORRECT_NUMBER", 5), ("CALL_ISSUER", 5), ("GENERIC_ERROR", 5),
                 ("INVALID_NUMBER", 3.5), ("INVALID_EXPIRY_DATE", 3), ("INCORRECT_ADDRESS", 3), ("PICK_UP_CARD", 2.5),
                 ("INVALID_CVC", 2.5), ("PAYMENT_METHOD_UNAVAILABLE", 2), ("INCORRECT_PIN", 1.2), ("INVALID_AMOUNT", 1),
                 ("INVALID_COUNTRY", 1), ("CONFIG_ERROR", 0.8), ("UNSUPPORTED_FEATURE", 0.5),
                 ("TEST_MODE_LIVE_CARD", 0.4))
AMAZON_CODES = (("AMAZON_PAYMENTS_INVALID_PAYMENT_METHOD", 3), ("AMAZON_PAYMENTS_STALE", 2),
                ("AMAZON_PAYMENTS_ORDER_REFERENCE_CANCELED", 1), ("AMAZON_PAYMENTS_MAX_AMOUNT_CHARGED", 0.5))
# codes a failed capture of a lapsed approval and a failed refund show (no code names the lapse)
CAPTURE_FAIL_CODES = (("GENERIC_ERROR", 4), ("PROCESSING_ERROR", 4), ("CARD_DECLINED", 2), ("INVALID_AMOUNT", 1),
                      ("CONFIG_ERROR", 0.5))
REFUND_FAIL_CODES = (("PROCESSING_ERROR", 5), ("GENERIC_ERROR", 3), ("CARD_DECLINED", 2), ("EXPIRED_CARD", 1.5),
                     ("INVALID_NUMBER", 1), ("CALL_ISSUER", 1), ("CONFIG_ERROR", 0.5))

# ---------------------------------------------------------------- refund notes, order notes, tags

# The note a store's returns flow (a returns app, or the platform's own return flow) writes on every refund it makes.
# {app}: the store's returns app; {k}: the return's number on the order (1, 2); {amt}: the amount refunded.
RETURN_PLATFORM_NOTES = (
    "Return processed", "Return received", "Refund for returned items", "Returned items refunded", "Return approved",
    "Return #{k} closed", "Items returned", "Customer return", "Return - refunded", "Refund issued for return",
    "{app}: return refunded", "Processed by {app}", "{app} return", "Return via {app}", "Returned to warehouse",
    "RTS", "Return completed", "Refund approved", "Return refund", "Return accepted", "Return #{k} received",
    "Refund for return #{k}", "Marked returned (return #{k})", "{app} - refund issued", "Return {k} processed",
    "Refund created by {app}", "Returned", "return", "Return - restocked", "Refund: returned goods",
    "Refunding {amt} for return #{k}", "{app} refund {amt}", "Return or exchange processed",
    "Exchange/return refund", "{app}: return or exchange", "Returned - no exchange",
)
STORE_CREDIT_SUFFIX = ("", " (store credit)", " - store credit", " - credit issued", " / credit")
CANCEL_NOTES = ("Order cancelled", "Canceled order", "Order canceled by customer", "Cancelled - refunded", "Cancellation",
                "order cancelled", "Canceled", "Order voided", "Cancelled per customer request", "Customer cancelled",
                "Cancelled by staff", "Order cancellation", "Cancelled order - full refund", "CXL")
# A checkout or app note a store's orders carry again and again ({app}: an ops or checkout app).
DOMINANT_NOTES = (
    "Gift order", "Order placed through {app}", "Delivery instructions:\nLeave at front door", "Gift message: (none)",
    "No gift message", "Sent from the {app} app", "Please leave at the door", "Created by {app}", "Ship asap",
    "Thank you!", "N/A", "Gift: No", "Gift wrap: No\nGift message: -", "Order source: {app}",
    "Leave package at door if no one is home", "Authority to leave: Yes", "Signature: not required",
    "Checkout note:\n-", "Synced by {app}", "Gift receipt requested", "Please do not include invoice",
    "Shipping protection: declined", "Customer agreed to terms at checkout", "Packed by {app}",
    "Gift: No\nGift message:\nDelivery instructions:", "Order notes:\n(none)\nSource: {app}",
    "Delivery instructions: Leave at door\nAuthority to leave: Yes", "Is this a gift? No\nGift wrap: No",
    "Marketing consent: yes\nSMS consent: no", "Packing slip: no prices\nGift receipt: no",
    "Pickup point: none\nPreferred carrier: any", "Delivery date: flexible\nDelivery window: any time",
    "Order created via {app}\nSync status: complete", "Customer type: retail\nPrice list: default",
    "Please note: orders placed after 2pm ship the next business day. Thank you for shopping with us!",
    "Gift: No\nGift wrap: No\nGift message: -\nDelivery instructions: -\nPreferred delivery date: -",
    "Order synced to {app}\nWarehouse: Main\nShipping method: Standard\nPacking: standard box\nInsert: thank-you card",
    "Customer accepted the terms of sale and the returns policy at checkout. Marketing consent: yes. SMS consent: no.",
    "By placing this order the customer agreed to receive order updates by email and text message from {app}.",
    "Delivery instructions: please leave the parcel in a safe place out of sight, or with a neighbour if no one is home",
)
# Structured notes some checkouts and apps write, one per order, with a date or a code on separate lines.
STRUCTURED_NOTES = ("delivery", "gift", "pickup_window", "app_ref", "survey")
SURVEY_OPTIONS = ("Friend or family", "Social media", "Podcast", "Search engine", "Other", "An ad", "Newsletter",
                  "Event or market", "Word of mouth", "Blog or article", "Gift recipient", "Saw it in a store",
                  "Coworker", "Online review", "Influencer", "Radio", "Billboard", "Returning customer")
WINDOW_NOTES = ("side door", "front desk", "mailroom", "back porch", "call on arrival", "leave with neighbour",
                "ring bell twice", "gate code at the box", "garage, code on file", "reception, 2nd floor",
                "do not leave unattended", "behind the planter", "loading dock B", "concierge")
GIFT_MESSAGES = ("Happy birthday! Love you lots", "Congrats on the new place!!", "Thinking of you this week",
                 "Enjoy :) see you soon", "Merry early Christmas from all of us", "Happy anniversary, here's to many more",
                 "Get well soon - we miss you at work", "Thank you for everything this year", "xo, can't wait to see you",
                 "Welcome to the world little one", "Happy retirement!", "So proud of you, graduate",
                 "For the best teacher ever", "Sorry I missed your party!", "Just because", "Happy Mother's Day mom",
                 "Happy Father's Day dad", "Bon voyage!", "With love and sympathy", "Cheers to 30 years")
# The tag a store's main app or workflow puts on most tagged orders (real: the commonest tag is on 79% of tagged
# orders at the median store). {app}: an ops app's name.
# carriers a store uses now and then besides its main ones: regional carriers at home, partners for parcels abroad
EXTRA_CARRIERS = {
    "US": ["LaserShip", "Spee-Dee Delivery", "UniUni", "GLS US", "Veho", "Better Trucks", "LSO", "Pitney Bowes"],
    "CA": ["Canpar", "Intelcom", "UniUni", "GLS Canada", "Loomis", "Nationex", "Chit Chats"],
}
ABROAD_CARRIERS = {
    "US": ["DHL Express", "Asendia", "Passport", "Canada Post", "Royal Mail", "Australia Post", "Purolator"],
    "CA": ["USPS", "DHL Express", "Asendia", "DHL eCommerce"],
}
# ---------------------------------------------------------------- build 3: payment names, sync lags, note habits
# Wallet and BNPL providers as the platform shows them (base_rates_v1 q01: the lower-case ids hardly appear at the
# non-held-out stores; providers show under their own names). Shop Pay Installments is paid through shopify_payments.
WALLET_NAMES = {
    "afterpay": ("Afterpay", "Afterpay Pay in 4", "Afterpay Checkout"),
    "klarna": ("Klarna", "Klarna Payments", "Klarna Pay Later"),
    "affirm": ("Affirm", "Affirm Payments", "Affirm Pay Over Time"),
    "sezzle": ("Sezzle", "Sezzle Pay", "Sezzle Checkout"),
    "amazon_payments": ("Amazon Pay",),
    "paypal": ("paypal",),
}
# a third-party card processor behind app-made orders (subscriptions, headless storefronts, in-app checkouts)
APP_PROCESSOR_NAMES = ("Stripe Payments", "Stripe Cards", "Braintree Payments", "Braintree Cards",
                       "Authorize.Net Payments", "Apple Pay (in app)", "Adyen Cards", "Checkout.com Cards")
# a processor on part of the web checkout: health-account cards, or a second card processor
HEALTH_PROCESSOR_NAMES = ("HSA/FSA Pay", "Health Card Checkout", "FSA Card Pay")
CARD_PROCESSOR_NAMES = ("Authorize.Net Payments", "Stripe Payments", "Braintree Payments", "NMI Payments")
# a cross-border checkout that takes the payment for orders abroad
CROSS_BORDER_NAMES = ("Global Checkout Payments", "Borderless Checkout", "CrossBorder Payments", "Intl Checkout Pay")
# the buyer's payment method as a marketplace channel reports it on its orders
MARKETPLACE_METHODS = ("Card", "Card payment", "PayPal", "Apple Pay", "Google Pay", "Pay Later", "Venmo")
# notes on return refunds that leave the order partly refunded (a fee kept, shipping kept, some items back)
PARTIAL_RETURN_NOTES = ("Partial refund - return", "Partial refund for returned items", "Partial refund (return)",
                        "Return - partial refund", "Partial refund, items returned", "partial refund - returned")
# reason-led notes on refunds that are not returns: (kind -> phrasings); every lost phrasing says the parcel never
# arrived, as RETURN_READING needs (kept goods keep the voice's own varied notes: real packs' kept-goods refunds seldom
# use the stock words)
REASON_NOTES = {
    "lost": ("Lost in transit", "Parcel lost - refunded", "Not received - refunded", "Never arrived"),
    "never_shipped": ("Out of stock", "Item out of stock - refunded", "Backordered item cancelled", "Sold out - refunded",
                      "Unavailable item refunded", "OOS refund"),
    "adjustment": ("Price adjustment", "Price match", "Promo code not applied", "Goodwill credit", "Courtesy refund",
                   "Discount honored after order", "Price drop adjustment"),
    "cancel": ("Order cancelled", "Cancelled before shipping", "Customer cancelled", "Cancelled - full refund"),
    "shipping": ("Shipping refund - courtesy", "Courtesy shipping refund", "Shipping adjustment"),
}
# an ops app's order log (long, several lines): the stores whose notes run long
ORDER_LOG_FIELDS = ("Channel", "Packing", "Gift wrap", "Delivery notes", "Warehouse", "Priority", "Insert", "Box size",
                    "Picked by", "Verified")

DOMINANT_TAGS = (
    "Online Store", "online order", "Web Order", "synced", "ERP Synced", "Shipped", "Paid", "WMS", "3PL",
    "pickpack", "Ready to Ship", "{app}", "{app} Synced", "D2C", "Retail", "Website", "Order Desk", "Picked",
    "Sent to Warehouse", "Label Created", "Order Confirmed", "Risk Checked", "Online Order", "Web Shop",
    "Main Store", "Sent to 3PL", "Low Risk", "Ready for Pickup Pack", "Exported to ERP", "Fulfilment Queue",
    "Paid Online", "Retail Customer", "Standard Order", "US Order", "Domestic Order", "Shop Order", "{app} Order",
)

# ---------------------------------------------------------------- shipping

STANDARD_TITLES = ("Standard Shipping", "Standard", "Standard (3-7 business days)", "Ground", "Economy Shipping",
                   "Standard Delivery", "Ground Shipping", "Regular Shipping", "Shipping", "Flat Rate Shipping",
                   "Standard Ground", "Standard Shipping (5-8 Business Days)", "Economy", "Tracked Shipping")
EXPRESS_TITLES = ("Express Shipping", "Expedited Shipping", "Express", "2-Day Shipping", "Priority Shipping",
                  "Overnight", "Next Day", "Express (1-3 business days)", "Rush Shipping", "Priority")
FREE_TITLES = ("Free Shipping", "Free Standard Shipping", "FREE SHIPPING", "Free Shipping on orders ${t}+",
               "Free Ground Shipping", "Free Economy Shipping", "Free shipping over ${t}", "Free Delivery")
INTL_TITLES = ("International Shipping", "International Standard", "Worldwide Shipping", "International Express",
               "International Tracked", "Global Shipping", "International Economy")
CALCULATED_TITLES = ("Ground Advantage", "Priority Mail", "Priority Mail Express", "Ground", "2nd Day Air",
                     "Next Day Air Saver", "Express Saver", "Home Delivery", "Standard Overnight", "2Day",
                     "3 Day Select", "Expedited Parcel", "Xpresspost", "Regular Parcel", "Priority Overnight",
                     "First-Class Package", "SurePost", "Economy Ground")
NEAR_TITLES = ("Local Delivery", "Same Day Delivery", "Courier")
SUBSCRIPTION_TITLES = ("Subscription Shipping", "Subscription - Free Shipping", "Recurring Order Shipping",
                       "Auto-ship Shipping")
STAFF_SHIP_TITLES = ("Custom", "Shipping", "Free shipping", "Standard", "Manual shipping", "Free")

# ---------------------------------------------------------------- discounts and codes

CAMPAIGN_NAMES = ("Spring Sale", "Summer Sale", "Fall Sale", "Winter Sale", "Anniversary Sale", "Flash Sale",
                  "Weekend Sale", "Friends & Family", "Early Access", "VIP Sale", "Mid-Season Sale", "Clearance",
                  "Back to School", "4th of July Sale", "Mother's Day Sale", "Father's Day Sale", "Holiday Sale",
                  "Cyber Week", "End of Season", "Warehouse Sale", "Birthday Sale", "Members Week", "Restock Sale",
                  "Fall Favorites", "Summer Send-Off", "Halloween Sale", "Early Black Friday", "Singles Day")
SALE_TITLE_FORMS = ("{name}", "{name} {pct}% Off", "{name} - {pct}% off", "{NAME}", "{pct}% Off {name}",
                    "{name} ({pct}% off)", "{name} Savings", "{name}: {pct}% off sitewide")
PROMO_FORMS = ("{item} {pct}% off", "{pct}% off {item}", "{item} Sale", "Buy 2 {item}, save {pct}%",
               "{item} - {pct}% OFF", "Save {pct}% on {item}", "{item} promo", "{item} deal")
TIER_FORMS = ("Spend ${a}, save ${b}", "${b} off orders over ${a}", "Save ${b} when you spend ${a}",
              "Tiered discount ${b}", "${b} OFF ${a}+")
LOYALTY_FORMS = ("{pts} points redeemed", "Rewards: ${x} off", "${x} off reward", "{app}: ${x} off",
                 "Loyalty reward ${x}", "${x} Reward", "{pts} pts - ${x} off")
PP_FORMS = ("{app} offer", "{app} upsell", "Thank you page offer", "One-time offer", "Exclusive offer: {pct}% off",
            "Add-on discount", "Post-checkout deal", "{pct}% off - offer", "OCU {pct}", "{app} - {pct}% OFF",
            "{pct}% OFF", "Special offer", "Order bump", "Upgrade offer {pct}%", "{app}")
EXCHANGE_TITLES = ("Return credit", "{app} credit", "Exchange order", "Store credit", "Credit from return",
                   "Even exchange", "Replacement order", "{app}", "Return value", "{app} exchange", "Credit applied",
                   "Order credit", "Swap credit", "{app} order")
REPLACEMENT_TITLES = ("Replacement", "No charge", "CS courtesy", "Customer service", "Reship", "Warranty", "100% off",
                      "Courtesy", "Comp", "Make good", "Customer care")
REPLACEMENT_CODES = ("REPLACE", "NOCHARGE", "CS100", "RESHIP", "CSFREE", "WARRANTY", "COMP100", "CARE100", "FREE100")
GIFT_TITLES = ("Gifted", "Influencer", "PR", "Seeding", "Creator gift", "100% off", "Collab", "Marketing", "Gift",
               "Free product", "Sample")
SAMPLE_TITLES = ("Free sample", "Sample", "Creator sample", "Free gift", "Gift with purchase", "Promo item",
                 "Free item")
SEED_CODES = ("GIFTED", "PRSEND", "COLLAB100", "SEEDING", "CREATOR", "PR100", "INFLUENCE", "MKTG100", "TEAMGIFT")
BUNDLE_TITLES = ("Bundle discount", "{set} savings", "Kit price", "Build a box", "Set discount", "{app}",
                 "Bundle & save", "{set} bundle", "Bundle price", "Combo discount")
MANUAL_TITLES = ("Custom discount", "Discount", "CS courtesy", "friends & family", "damaged box", "loyal customer",
                 "price match", "staff discount", "employee", "wholesale", "event discount", "VIP {pct}%",
                 "goodwill", "{pct}% off", "late delivery credit", "repeat customer", "trade discount",
                 "influencer", "sorry for the wait", "bulk order", "Custom {pct}%", "special pricing",
                 "manager approved", "phone order discount", "local customer")
CODE_WORDS = ("SAVE", "FALL", "SUMMER", "SPRING", "HOLIDAY", "THANKS", "EMAIL", "SMS", "TEXT", "FLASH", "WEEKEND",
              "VIP", "BFCM", "CYBER", "COZY", "TREAT", "HAPPY", "LOYAL", "SHOP", "EXTRA", "BUNDLE", "GIFT", "FRIEND",
              "SECRET", "INSIDER", "LAUNCH", "BDAY", "REFER", "WINBACK", "MISSYOU", "BACK", "FIRST", "APP")
UNIQUE_CODE_FORMS = ("{w}-{x6}", "{x8}", "{w}{x5}", "{w}-{x4}-{x4}", "{w}{yy}{d5}", "{x10}", "{w}_{x6}", "{d4}-{x4}")

# ---------------------------------------------------------------- test orders

TEST_LEXICONS = {
    # codes, product titles, tags, words the store's test notes use (texts.StoreVoice reads "words")
    "test": (("TEST100", "STAFFTEST", "TESTORDER", "TEST-FREE", "DEVTEST", "TEST"),
             ("Test Product", "TEST ITEM - DO NOT BUY", "Test product (do not ship)", "Checkout Test"),
             ("TEST", "test", "test-order", "testing", "TEST ORDER", "qa-test", "internal-test", "test-do-not-ship"),
             "test"),
    "qa": (("QA100", "QA-FREE", "QAONLY", "QA2026"),
           ("QA item", "QA - do not buy", "QA sku", "Checkout QA"),
           ("QA", "qa", "qa-order", "QA ORDER", "qa_check"),
           "qa"),
    "internal": (("INTERNAL100", "STAFF100", "TEAM100", "OFFICE100"),
                 ("Internal - do not buy", "Staff use only", "Internal item", "Office order item"),
                 ("internal", "staff-order", "INTERNAL", "team-order", "do-not-ship"),
                 "internal"),
    "dummy": (("DUMMY100", "CHECK100", "DRYRUN", "ZERO100"),
              ("Checkout check", "$1 item", "Dummy product", "Placeholder item"),
              ("dummy", "dry-run", "checkout-check", "DUMMY", "ignore"),
              "dummy"),
}

# ---------------------------------------------------------------- tax jurisdictions

_PLACE_A = ("Ash", "Bell", "Cedar", "Clear", "Elm", "Fair", "Glen", "Green", "Hart", "Hazel", "Lake", "Lin", "Maple",
            "Mill", "Oak", "Pine", "Red", "River", "Rock", "Rose", "Sand", "Silver", "Spring", "Stone", "Sun", "West",
            "East", "North", "South", "Brook", "Clay", "Copper", "Deer", "Eagle", "Fox", "Granite", "Hawk", "Iron",
            "Kings", "Lime", "Marsh", "New", "Old", "Pleasant", "Quarry", "Raven", "Salt", "Timber", "Valley", "Wolf",
            "Willow", "Bay", "Bluff", "Briar", "Cherry", "Cotton", "Crystal", "Dover", "Flint", "Forest", "Gold")
_PLACE_B = ("field", "ford", "ton", "ville", "wood", "dale", "mont", "view", "port", "burg", "brook", "haven", "ridge",
            "wick", "worth", "land", "stead", "crest", "gate", "mere", "side", "shire", "well", "springs", " Falls",
            " Hills", " Grove", " Point", " Creek", " Valley", " Heights", " Park", " City", " Harbor", " Junction")


def _place(r: random.Random) -> str:
    a, b = r.choice(_PLACE_A), r.choice(_PLACE_B)
    name = a + b if not b.startswith(" ") else a + b
    return name[0].upper() + name[1:]


# state -> (counties, cities per county (mean), share of orders with a city tax, share with a district tax). States not
# listed collect state tax only (or none). Sizes grow with population, so a store's distinct tax titles grow with its
# volume in its nexus states as real stores' do (from about a hundred to a few thousand distinct titles a quarter).
LOCAL_TAX = {
    "CA": (58, 9, 0.55, 0.75), "TX": (120, 5, 0.85, 0.35), "NY": (62, 2, 0.15, 0.25), "FL": (67, 1, 0.0, 0.2),
    "IL": (60, 3, 0.55, 0.3), "PA": (40, 1, 0.08, 0.0), "OH": (88, 1, 0.0, 0.15), "GA": (80, 1, 0.08, 0.4),
    "NC": (60, 1, 0.0, 0.25), "VA": (40, 1, 0.0, 0.3), "WA": (39, 5, 0.85, 0.35), "AZ": (15, 6, 0.75, 0.1),
    "TN": (60, 2, 0.35, 0.0), "MO": (60, 3, 0.6, 0.45), "WI": (50, 1, 0.0, 0.08), "CO": (40, 4, 0.7, 0.6),
    "MN": (40, 2, 0.35, 0.4), "SC": (40, 1, 0.0, 0.4), "UT": (29, 3, 0.6, 0.45), "NV": (17, 1, 0.0, 0.1),
    "AL": (50, 3, 0.7, 0.2), "AR": (45, 2, 0.55, 0.1), "IA": (50, 1, 0.0, 0.45), "KS": (60, 2, 0.55, 0.25),
    "LA": (50, 2, 0.6, 0.35), "NE": (40, 2, 0.5, 0.05), "NM": (25, 3, 0.7, 0.2), "ND": (25, 2, 0.5, 0.05),
    "OK": (50, 2, 0.75, 0.1), "SD": (30, 2, 0.6, 0.05), "WY": (23, 1, 0.0, 0.2), "VT": (10, 1, 0.3, 0.0),
    "HI": (4, 1, 0.0, 0.0), "ID": (10, 1, 0.1, 0.0), "WV": (20, 1, 0.25, 0.0), "MS": (20, 1, 0.1, 0.0),
}
COUNTY_WORD = {"LA": "Parish"}
CITY_FORMS = ("{c} City Tax", "{c} Municipal Tax", "{c} City Tax")
DISTRICT_FORMS = ("{d} District Tax", "{d} Special Tax", "{d} Transit Tax", "{d} SPD", "{d} Special District Tax")

_JURIS: dict = {}


def jurisdictions(state: str, state_rate: float):
    """A state's local tax jurisdictions, the same for every store (place names are synthetic):
    ([(county title, rate, weight, [(city title, rate)], city cum weights, [(district title, rate)])], county cum
    weights, share of orders with a city tax, share with a district tax). Local rates stay within a budget so the
    combined rate stays plausible (about 10.5% at most)."""
    if state in _JURIS:
        return _JURIS[state]
    spec = LOCAL_TAX.get(state)
    if not spec:
        _JURIS[state] = None
        return None
    n_county, per_county, p_city, p_district = spec
    r = random.Random(f"storesim21:jurisdictions:{state}")
    budget = max(0.006, 0.105 - state_rate)

    def rate(lo, hi):
        return round(budget * r.uniform(lo, hi) / 0.00025) * 0.00025

    used, counties = set(), []
    word = COUNTY_WORD.get(state, "County")

    def fresh():
        name = _place(r)
        while name in used:
            name = _place(r)
        used.add(name)
        return name

    for k in range(max(3, int(n_county * 0.7))):
        name = fresh()
        cities = [(r.choice(CITY_FORMS).format(c=fresh()), rate(0.1, 0.45))
                  for _ in range(max(1, int(round(per_county * r.uniform(0.2, 1.2)))))]
        districts = [(r.choice(DISTRICT_FORMS).format(d=fresh()), rate(0.02, 0.15)) for _ in range(r.randint(1, 3))]
        counties.append((f"{name} {word} Tax", rate(0.08, 0.5), 1.0 / (k + 1) ** 1.15, cities,
                         zipf_cum(len(cities), 1.1), districts))
    _JURIS[state] = (counties, list(accumulate(c[2] for c in counties)), p_city, p_district)
    return _JURIS[state]


# ---------------------------------------------------------------- the surface


class Surface:
    """One store's surface vocabulary and habits. Build once per store, after its config."""

    def __init__(self, seed: int, cfg, vendor: str):
        r = random.Random(f"storesim21:surface:{seed}")
        self.r = r
        u = r.random
        self.vendor = vendor
        self.apps = {role: app_name(r, role) for role in _APP_B}

        # ---- order names
        fmt = weighted(r, NAME_FORMATS)
        p = _initials(vendor, r)
        s = r.choice(("-US", "A", "-W", "-1", "WEB", "-D2C")) if "{s}" in fmt else ""
        self.name_fmt = fmt.replace("{p}", p).replace("{s}", s)

        # ---- when orders arrive (hour-of-day profile) and how fast parcels travel
        shift = r.choice((-2, -1, -1, 0, 0, 0, 0, 1, 1, 2))
        sharp = math.exp(r.gauss(-0.2, 0.4))
        self.hour_shape = (shift, sharp)
        # median transit days per store: real p10 1.86, median 3.30, p90 4.66
        self.transit_median = log_interp(u(), [(0.0, 1.2), (0.1, 1.86), (0.5, 3.3), (0.9, 4.66), (1.0, 6.5)])
        self.transit_sigma = r.uniform(0.25, 0.55)
        self.p_estimate = interp(u(), [(0.0, 0.1), (0.1, 0.4), (0.4, 0.9), (0.6, 1.0), (1.0, 1.0)])

        # ---- fulfillment display statuses
        picks = r.sample([x for x, _ in UNSCANNED_STATUSES], r.choice((1, 1, 1, 2, 2)))
        self.unscanned_mix = [(x, r.uniform(0.2, 1.0)) for x in picks]
        self.unscanned_status = picks[0]
        self.untracked_mix = [(x, w * r.uniform(0.2, 1.5)) for x, w in UNTRACKED_STATUSES]
        self.void_status = weighted(r, VOID_STATUSES)
        self.failure_mix = [(x, w * r.uniform(0.1, 1.5)) for x, w in FAILURE_STATUSES] if u() < 0.25 else \
            [(weighted(r, FAILURE_STATUSES), 1.0)]
        # fulfillments with no tracking at all (staff marking orders sent): real p10 0, median 1.0%, p90 31%
        self.p_untracked = log_interp(u(), [(0.0, 3e-4), (0.2, 0.004), (0.5, 0.02), (0.75, 0.07), (0.9, 0.3),
                                            (1.0, 0.5)]) if u() < 0.85 else 0.0
        self.p_void = log_interp(u(), [(0.0, 5e-4), (0.5, 0.004), (1.0, 0.03)])
        self.p_ofd = r.uniform(0.35, 0.9)  # in transit at export with delivery due within a day: out for delivery
        self.p_attempted = r.uniform(0.02, 0.12)
        self.p_delivery_failure = log_interp(u(), [(0.0, 5e-4), (0.5, 0.003), (1.0, 0.012)])
        # more carriers than the store's main ones (a regional carrier, a postal partner abroad, a 3PL's own)
        self.extra_carriers = r.sample(EXTRA_CARRIERS[cfg.country], r.choice((0, 1, 1, 2, 2, 3, 4)))
        self.abroad_carriers = r.sample(ABROAD_CARRIERS[cfg.country], r.choice((0, 1, 1, 2, 3)))

        # ---- payments: how often a payment fails, which codes, card approvals captured at once
        self.p_fail_pay = log_interp(u(), [(0.0, 0.006), (0.1, 0.012), (0.5, 0.03), (0.9, 0.08), (1.0, 0.12)])
        k = int(round(interp(u(), [(0.0, 9), (0.1, 12), (0.5, 18), (0.9, 22), (1.0, 24)])))
        pool = list(DECLINE_CODES)
        if any(g == "amazon_payments" for g, _ in cfg.processors):
            pool += list(AMAZON_CODES)
        keep = sorted(pool, key=lambda cw: -cw[1] * math.exp(r.gauss(0, 0.9)))[:max(3, k)]
        weights = [w ** 0.6 * math.exp(r.gauss(0, 0.6)) for _, w in keep]
        self.decline_codes = [c for c, _ in keep]
        self.decline_cum = list(accumulate(weights))
        # the wallet's own codes appear only on its own payments
        card = [(c, x) for (c, _), x in zip(keep, weights) if not c.startswith("AMAZON_")]
        self.card_codes = [c for c, _ in card]
        self.card_cum = list(accumulate(x for _, x in card))
        self.capture_fail_code = weighted(r, CAPTURE_FAIL_CODES)
        self.refund_fail_codes = [weighted(r, REFUND_FAIL_CODES) for _ in range(r.randint(1, 3))]
        # payments recorded as an approval and its capture a few seconds later (real: AUTHORIZATION is 31% of
        # transactions at the median pack, up to half)
        share = interp(u(), [(0.0, 0.0), (0.1, 0.008), (0.5, 0.31), (0.9, 0.5), (1.0, 0.5)])
        self.p_auth_capture = min(1.0, share / max(1e-6, 1.0 - share) * 1.12)

        # ---- refund notes: the returns flow's own note, a fixed cancel note
        fixed = [t for t in RETURN_PLATFORM_NOTES if "{amt}" not in t]
        varying = [t for t in RETURN_PLATFORM_NOTES if "{amt}" in t]
        self.credit_suffix = r.choice(STORE_CREDIT_SUFFIX)
        # the commonest note's share of noted refunds: real p10 14%, median 53%, p90 84%
        top = interp(u(), [(0.0, 0.03), (0.1, 0.14), (0.5, 0.53), (0.9, 0.84), (1.0, 0.95)])
        # most noted refunds carry a flow's own note (real: the commonest note is 53% of noted refunds and there are
        # 0.28 distinct notes per noted refund at the median store); a store whose flow note quotes the amount has
        # no single dominant note
        tmpl = r.choice(varying if top < 0.25 else fixed)
        self.return_note = tmpl.replace("{app}", self.apps["returns"])
        self.p_return_note = min(0.98, max(0.15, top * r.uniform(1.4, 1.8)))
        self.cancel_note = r.choice(CANCEL_NOTES) if u() < 0.88 else None
        self.p_cancel_note = r.uniform(0.8, 1.0) if self.cancel_note else 0.0
        self.refund_label_rate = r.choice((0.0, 0.02, 0.05, 0.12, 0.25))  # staff who write one or two words

        # ---- order notes: a note the store's checkout or app writes again and again, structured notes
        top = interp(u(), [(0.0, 0.0), (0.1, 0.015), (0.5, 0.4), (0.9, 0.97), (1.0, 1.0)])
        note = r.choice(DOMINANT_NOTES).replace("{app}", self.apps["ops"])
        form = r.randrange(7)  # the store's own wording of its checkout's note
        self.dominant_note = (note if form == 0 else note.lower() if form == 1 else note.upper() if form == 2 else
                              f"Note: {note}" if form == 3 else f"{note}." if form == 4 else
                              f"{note}\n-- {self.apps['ops']}" if form == 5 else f"[{self.apps['ops']}] {note}")
        self.p_dominant_note = min(1.0, top * r.uniform(0.7, 1.0))
        self.structured_note = r.choice(STRUCTURED_NOTES)
        # the store's checkout fields: its own labels and options, so two stores never share these notes
        self.note_labels = {
            "delivery": r.choice((("Delivery Date", "Delivery Day"), ("Requested delivery", "Day"),
                                  ("Preferred date", "Weekday"), ("Deliver on", "Day of week"))),
            "gift": r.choice(("Gift message", "Gift Note", "Message for the recipient", "Card message", "Gift card text")),
            "window": r.choice(("Preferred delivery window", "Delivery time", "Time slot", "Drop-off window")),
            "survey": r.choice(("How did you hear about us?", "Where did you find us?", "How did you find {shop}?",
                                "What brought you to {shop}?", "Referral source", "Heard about us from")),
        }
        self.survey_options = r.sample(SURVEY_OPTIONS, r.randint(4, 9))
        self.window_notes = r.sample(WINDOW_NOTES, r.randint(3, 7))
        self.p_structured_note = interp(u(), [(0.0, 0.0), (0.12, 0.03), (0.4, 0.25), (0.9, 0.9), (1.0, 0.98)])

        # ---- tags: the commonest tag's share of tagged orders (real p10 39%, median 79%, p90 99.8%)
        spaced = [t for t in DOMINANT_TAGS if " " in t]
        self.dominant_tag = r.choice(spaced if u() < 0.6 else DOMINANT_TAGS).replace("{app}", self.apps["ops"])
        self.dominant_tag_top = 0.92 * interp(u(), [(0.0, 0.12), (0.1, 0.39), (0.5, 0.79), (0.9, 0.998), (1.0, 1.0)])

        # ---- shipping rates
        self.calculated = u() < 0.6  # carrier-calculated rates (more distinct prices and titles)
        self.free_all = u() < 0.22  # free shipping on every domestic order
        n_titles = int(round(log_interp(u(), [(0.0, 2), (0.1, 4), (0.5, 10), (0.9, 20), (1.0, 28)])))
        self.ship_titles = self._shipping_titles(r, n_titles, cfg)
        self.ship_code_style = r.choice(("lower", "title", "snake", "id", "same"))
        self.p_express = r.uniform(0.04, 0.2)
        self.flat_prices = sorted({r.choice((3.99, 4.95, 4.99, 5.0, 5.95, 5.99, 6.5, 6.95, 7.0, 7.95, 8.95, 9.95))
                                   for _ in range(r.randint(1, 4))})
        self.express_prices = sorted({r.choice((9.95, 12.95, 14.95, 15.0, 19.95, 24.95, 29.95)) for _ in range(r.randint(1, 4))})
        self.intl_prices = sorted({r.choice((12.95, 14.95, 19.95, 24.95, 29.95, 34.95, 39.95, 49.95))
                                   for _ in range(r.randint(1, 6))})
        self.express_mult = r.choice((1.8, 2.0, 2.2, 2.5, 3.0))
        self.intl_mult = r.choice((2.2, 2.6, 3.0, 3.5, 4.0))
        self.calc = (r.uniform(3.5, 7.5), r.uniform(0.4, 2.2), r.uniform(0.3, 1.2))  # base, per unit, per zone step
        self.zones = r.randint(3, 8)
        self.free_over = float(r.choice((35, 49, 50, 59, 75, 75, 99, 100, 125, 150)))
        self.near_share = r.uniform(0.005, 0.03) if u() < 0.12 else 0.0

        # ---- automatic discounts: campaigns, product promos, cart tiers, loyalty, staff discounts
        self.sale_title_form = r.choice(SALE_TITLE_FORMS)
        n_auto = log_interp(u(), [(0.0, 3), (0.1, 7), (0.5, 39), (0.9, 159), (1.0, 260)])  # 3-month target
        self.campaign_rate = min(6.0, max(1.0, n_auto * 0.12))  # campaigns per quarter
        self.promo_per_month = max(0, int(round(n_auto * r.uniform(0.35, 0.6))))
        self.promo_form = [r.choice(PROMO_FORMS) for _ in range(r.randint(1, 3))]
        self.p_promo_line = r.uniform(0.25, 0.6)  # a promoted product's line gets the promo while it runs
        self.tiers = sorted({(a, b) for a, b in ((r.choice((50, 75, 100, 125, 150, 200)), r.choice((5, 10, 15, 20, 25)))
                                                 for _ in range(r.randint(1, 3)))}) if u() < 0.35 else []
        self.tier_form = r.choice(TIER_FORMS)
        self.p_tier = r.uniform(0.2, 0.7)
        self.loyalty = u() < 0.4
        self.loyalty_form = r.choice(LOYALTY_FORMS).replace("{app}", self.apps["loyalty"])
        self.p_loyalty = log_interp(u(), [(0.0, 0.003), (0.5, 0.02), (1.0, 0.08)]) if self.loyalty else 0.0
        self.p_manual_discount = log_interp(u(), [(0.0, 0.02), (0.5, 0.15), (1.0, 0.5)])  # of draft/phone orders
        self.manual_titles = [r.choice(MANUAL_TITLES) for _ in range(r.randint(3, 10))]
        self.p_manual_free_text = interp(u(), [(0.0, 0.0), (0.5, 0.25), (1.0, 0.8)])

        # ---- discount codes beyond the welcome codes: campaign codes, creators' codes, unique single-use codes
        n_codes = log_interp(u(), [(0.0, 3), (0.1, 9.4), (0.5, 48), (0.9, 202), (1.0, 330)])  # per 1,000 orders
        self.unique_code_share = min(0.95, n_codes / 1000.0 / 0.12)  # of the orders that use a code
        self.unique_forms = [r.choice(UNIQUE_CODE_FORMS) for _ in range(r.randint(1, 3))]
        self.unique_words = r.sample(CODE_WORDS, r.randint(1, 4))
        self.campaign_codes = []
        for _ in range(r.randint(2, 9)):
            self.campaign_codes.append((f"{r.choice(CODE_WORDS)}{r.choice((10, 15, 20, 25, 30, ''))}",
                                        r.choice((10, 15, 20, 25))))
        from texts import _NAMES  # synthetic first names
        n_creators = int(log_interp(u(), [(0.0, 1), (0.5, 8), (1.0, 60)])) if u() < 0.6 else 0
        self.creator_codes = [(f"{r.choice(_NAMES).upper()}{r.choice((10, 15, 20, ''))}", r.choice((10, 15, 20)))
                              for _ in range(n_creators)]

        # ---- apps' own titles and codes for free orders, add-ons, sets
        self.pp_title = r.choice(PP_FORMS).replace("{app}", self.apps["upsell"])
        self.exchange_title = r.choice(EXCHANGE_TITLES).replace("{app}", self.apps["returns"]) if u() < 0.75 else None
        pre = "".join(ch for ch in self.apps["returns"].upper() if ch.isalpha())[:r.choice((2, 3))]
        self.exchange_code_form = r.choice((f"{pre}-{{x6}}", f"{pre}{{d6}}", f"{pre}{{yy}}{{d4}}", "{x8}",
                                            f"{pre}-{{d5}}", None, None))
        self.replacement_codes = r.sample(REPLACEMENT_CODES, r.randint(1, 3))
        self.replacement_titles = r.sample(REPLACEMENT_TITLES, r.randint(1, 3))
        self.p_replacement_code = r.uniform(0.2, 0.8)
        self.gift_title = r.choice(GIFT_TITLES)
        self.sample_title = r.choice(SAMPLE_TITLES)
        self.seed_code = r.choice(SEED_CODES)
        self.bundle_title = r.choice(BUNDLE_TITLES).replace("{app}", self.apps["bundle"])
        self.set_style = "spread" if u() < 0.6 else "discount"
        # reships of a label that never moved: noted now and then, seldom in words about the label (rare in real
        # stores)
        self.p_reship_note = r.uniform(0.05, 0.45)
        self.p_label_words = r.uniform(0.05, 0.4)

        # ---- tax: the states where the store collects (real: tax on 13% / 56% / 87% of orders)
        self.tax_target = interp(u(), [(0.0, 0.02), (0.1, 0.13), (0.5, 0.56), (0.9, 0.87), (1.0, 0.97)])
        self.nexus_noise = r.random()

        # ---- catalogue habits
        mode = weighted(r, (("00", 0.3), ("99", 0.2), ("95", 0.07), ("mixed", 0.43)))
        self.price_mix = {"00": ((0.0, 0.03), (0.0, 0.02), (0.85, 0.99)), "99": ((0.8, 0.99), (0.0, 0.05), (0.0, 0.1)),
                          "95": ((0.0, 0.1), (0.75, 0.95), (0.0, 0.1)),
                          "mixed": ((0.03, 0.4), (0.0, 0.12), (0.15, 0.55))}[mode]
        self.price_mix = tuple(r.uniform(*x) for x in self.price_mix)  # (.99, .95, .00); the rest other cents
        self.p_compare_at = interp(u(), [(0.0, 0.0), (0.1, 0.01), (0.5, 0.5), (0.9, 1.0), (1.0, 1.0)])
        self.p_default_variant = interp(u(), [(0.0, 0.0), (0.1, 0.002), (0.5, 0.12), (0.9, 0.95), (1.0, 1.0)])
        self.default_variant_title = "Default Title" if u() < 0.8 else ""
        n_vendors = int(round(log_interp(u(), [(0.0, 1), (0.25, 1), (0.45, 2.5), (0.9, 10), (1.0, 14)])))
        self.n_vendors = max(1, n_vendors)
        self.p_blank_type = interp(u(), [(0.0, 0.0), (0.45, 0.0), (0.6, 0.03), (0.9, 0.3), (1.0, 0.45)])
        self.p_blank_sku = r.uniform(0.005, 0.04) if u() < 0.15 else 0.0
        self.title_extra = interp(u(), [(0.0, -0.8), (0.25, -0.2), (0.5, 0.4), (0.9, 3.0), (1.0, 4.5)])
        self.giftcard_type = r.choice(("Gift Card", "Gift Card", "gift card", "Gift Cards", ""))
        self.giftcard_sku = r.choice(("", "", "", "GC-{a}", "GIFT{a}", "GIFTCARD-{a}", "EGIFT-{a}"))
        self.protection_type = r.choice(("Insurance", "Shipping Protection", "Package Protection", "", "Protection"))

        # ---- test orders: the store's own words for them
        self.test_lexicon = weighted(r, (("test", 0.6), ("qa", 0.13), ("internal", 0.14), ("dummy", 0.13)))

        # ---- order records
        self.auto_archive = u() < 0.88
        self.renewal_hour = r.uniform(0.5, 10.0)
        self.renewal_per_second = r.choice((1, 2, 2, 3, 4, 6))
        self.sync_minutes = r.choice((5, 10, 15, 30, 60)) if u() < 0.7 else 0  # app and marketplace orders arrive in runs

        # ---- optional columns (real packs: line name 63%, inventory 60%, product tags 36%)
        self.col_line_name = u() < 0.63
        self.col_inventory = u() < 0.6
        self.col_product_tags = u() < 0.36

        # ---- build 3 (its own stream, so every draw above stays put)
        b3 = random.Random(f"storesim21:surface-b3:{seed}")
        # payment names (base_rates_v1 q01, non-held-out stores): wallets and BNPL under their display names;
        # a third-party processor on app-made orders (Stripe-, Authorize.Net-, Apple Pay- and Braintree-named
        # processors: about 120 store uses among ~500 stores, mostly on app orders); a processor on part of the web
        # checkout (health-account cards at about 70 store uses, a second card processor at 35); a cross-border
        # checkout for orders abroad (about 30 stores)
        self.gateway_names = {g: b3.choice(names) for g, names in WALLET_NAMES.items()}
        self.app_gateway = b3.choice(APP_PROCESSOR_NAMES) if b3.random() < 0.16 else None
        self.p_app_gateway = b3.uniform(0.5, 1.0) if self.app_gateway else 0.0
        x = b3.random()
        self.web_gateway, self.p_web_gateway = None, 0.0
        if x < 0.1:
            self.web_gateway = b3.choice(HEALTH_PROCESSOR_NAMES)
            self.p_web_gateway = math.exp(b3.uniform(math.log(0.003), math.log(0.05)))
        elif x < 0.17:
            self.web_gateway = b3.choice(CARD_PROCESSOR_NAMES)
            self.p_web_gateway = b3.uniform(0.2, 0.95)
        self.abroad_gateway = b3.choice(CROSS_BORDER_NAMES) if b3.random() < 0.06 else None
        self.p_abroad_gateway = b3.uniform(0.6, 1.0) if self.abroad_gateway else 0.0
        # marketplace orders: the channel's own name, no gateway at all (109 stores show a blank gateway on app
        # orders), or the buyer's payment method as the channel reports it (about 25 stores)
        self.channel_style = {}
        self.marketplace_methods = b3.sample(MARKETPLACE_METHODS, 3)
        self._b3 = b3
        # orders an app creates a while after they were placed (base_rates_v1: 42% of stores have orders created
        # 1 min to 1 h after processed, 24% 1-24 h; per store the share created more than a minute late is 0 at the
        # median, 0.54% at p75 and 7.3% at p90; marketplace syncs are drawn with the channel)
        self.app_lag_share = min(0.5, 10 ** b3.gauss(math.log10(0.006), 1.3)) if b3.random() < 0.5 else 0.0
        self.p_app_lag_hours = b3.uniform(0.05, 0.4)  # of those, created hours rather than minutes later
        # refunds: return notes that say partial refund when the order stays partly refunded; reason-led notes on
        # refunds that are not returns (real stores name the reason on most noted refunds); returns that refund the
        # original shipping too when everything came back (not measured)
        self.p_partial_word = b3.choice((0.0, 0.3, 0.6, 0.85, 0.95, 1.0))
        self.partial_notes = b3.sample(PARTIAL_RETURN_NOTES, 2)
        self.p_reason_note = b3.uniform(0.65, 0.98)
        self.reason_notes = {k: b3.sample(v, min(len(v), 2)) for k, v in REASON_NOTES.items()}
        self.refund_ship_on_full_return = b3.random() < 0.35
        # long notes: an ops app that writes its order log into the note (real store median note length 50
        # characters, p90 227)
        self.order_log = b3.random() < 0.14
        if self.order_log:
            self.order_log_fields = b3.sample(ORDER_LOG_FIELDS, b3.randint(5, 9))
            self.structured_note = "order_log"
            self.p_structured_note = max(self.p_structured_note, b3.uniform(0.6, 0.95))
            self.p_dominant_note *= 0.3
        # tags: how steeply the store's automatic tags fall off, and how often other tags sit beside the main one
        self.tag_zipf = b3.uniform(0.7, 1.9)
        self.p_tag2 = b3.uniform(0.05, 0.6)
        self.p_tag3 = self.p_tag2 * b3.uniform(0.2, 0.7)
        self.p_cotag = interp(b3.random(), [(0.0, 0.05), (0.15, 0.3), (0.5, 0.75), (0.85, 0.95), (1.0, 1.0)])
        # wholesale drafts on payment terms (paid 8-35 days later); elsewhere marked paid when the draft is completed
        self.wholesale_terms = b3.random() < 0.08

    def gateway_name(self, gateway: str) -> str:
        """A wallet's or BNPL provider's name as this store's records show it."""
        return self.gateway_names.get(gateway, gateway)

    def alt_gateway(self, r: random.Random, app_made: bool, abroad: bool) -> str | None:
        """The processor that took this payment instead of the store's card processor, if any."""
        if app_made and self.app_gateway and r.random() < self.p_app_gateway:
            return self.app_gateway
        if abroad and self.abroad_gateway and r.random() < self.p_abroad_gateway:
            return self.abroad_gateway
        if self.web_gateway and r.random() < self.p_web_gateway:
            return self.web_gateway
        return None

    def channel_gateway(self, r: random.Random, source: str, name: str) -> str:
        """The gateway a marketplace channel's orders show: its own name, none, or the buyer's payment method."""
        style = self.channel_style.get(source)
        if style is None:
            style = self.channel_style[source] = weighted(self._b3, (("name", 0.58), ("blank", 0.32), ("method", 0.1)))
        if style == "blank":
            return ""
        if style == "method":
            return r.choice(self.marketplace_methods)
        return name

    # ------------------------------------------------------------ helpers

    def _shipping_titles(self, r, n, cfg):
        """The store's shipping-rate titles by kind of rate, n distinct titles in all."""
        out = {"standard": [r.choice(STANDARD_TITLES)], "express": [r.choice(EXPRESS_TITLES)],
               "free": [r.choice(FREE_TITLES)], "intl": [r.choice(INTL_TITLES)]}
        extra = max(0, n - 4)
        pools = [("standard", STANDARD_TITLES), ("express", EXPRESS_TITLES), ("intl", INTL_TITLES),
                 ("free", FREE_TITLES)]
        calc = list(CALCULATED_TITLES)
        r.shuffle(calc)
        for i in range(extra):
            if self.calculated:
                kind = "standard" if i % 3 else "express"
                title = calc[i % len(calc)]
            else:
                kind, pool = r.choice(pools)
                title = r.choice(pool)
            if title not in out[kind]:
                out[kind].append(title)
        if cfg.p_sub_start > 0 or cfg.renewal_share > 0:
            out["subscription"] = [r.choice(SUBSCRIPTION_TITLES)]
        out["staff"] = [r.choice(STAFF_SHIP_TITLES)]
        out["near"] = [r.choice(NEAR_TITLES)]
        return out

    def ship_code(self, title: str, kind: str) -> str:
        style = self.ship_code_style
        if style == "same":
            return title
        if style == "title":
            return kind.title()
        if style == "snake":
            return "_".join(w.lower() for w in title.replace("(", " ").replace(")", " ").split() if w.isalnum())
        if style == "id":
            return f"{zlib.crc32(title.encode()) % 900000 + 100000}"
        return kind.replace("_", "-")

    def hour_weights(self, base):
        shift, sharp = self.hour_shape
        w = [base[(h - shift) % 24] ** sharp for h in range(24)]
        return w

    # ---- per-order draws (r: the World's surface stream)

    def unscanned(self, r: random.Random) -> str:
        return weighted(r, self.unscanned_mix)

    def untracked(self, r: random.Random) -> str:
        return weighted(r, self.untracked_mix)

    def failure(self, r: random.Random) -> str:
        return weighted(r, self.failure_mix)

    def decline_code(self, r: random.Random, gateway: str = "") -> str:
        if gateway in ("amazon_payments", "Amazon Pay"):
            return r.choices(self.decline_codes, cum_weights=self.decline_cum)[0]
        return r.choices(self.card_codes, cum_weights=self.card_cum)[0]

    def refund_fail_code(self, r: random.Random) -> str:
        return r.choice(self.refund_fail_codes)

    def unique_code(self, r: random.Random) -> str:
        form = r.choice(self.unique_forms)
        return (form.replace("{w}", r.choice(self.unique_words)).replace("{yy}", "26")
                .replace("{x10}", alnum(r, 10)).replace("{x8}", alnum(r, 8)).replace("{x6}", alnum(r, 6))
                .replace("{x5}", alnum(r, 5)).replace("{x4}", alnum(r, 4), 1).replace("{x4}", alnum(r, 4))
                .replace("{d5}", f"{r.randint(0, 99999):05d}").replace("{d4}", f"{r.randint(0, 9999):04d}"))

    def exchange_code(self, r: random.Random):
        form = self.exchange_code_form
        if form is None:
            return None
        return (form.replace("{x6}", alnum(r, 6)).replace("{x8}", alnum(r, 8)).replace("{yy}", "26")
                .replace("{d6}", f"{r.randint(0, 999999):06d}").replace("{d5}", f"{r.randint(0, 99999):05d}")
                .replace("{d4}", f"{r.randint(0, 9999):04d}"))

    def sale_title(self, name: str, pct) -> str:
        return self.sale_title_form.format(name=name, NAME=name.upper(), pct=int(pct))

    def manual_title(self, r: random.Random, pct: float, voice=None) -> str:
        if voice is not None and r.random() < self.p_manual_free_text:
            text = voice.discount_reason()
            if text:
                return text
        return r.choice(self.manual_titles).format(pct=int(pct))

    def return_platform_note(self, k: int, amount: float, credit: bool, currency: str) -> str:
        sign = "C$" if currency == "CAD" else "$"
        note = self.return_note.format(k=k, amt=f"{sign}{amount:.2f}")
        return note + (self.credit_suffix if credit else "")

    def structured(self, r: random.Random, day, first_name=None) -> str:
        """A note the store's checkout fields write, in its own labels (several lines, often a date or a code)."""
        kind, lab = self.structured_note, self.note_labels
        if kind == "delivery":
            d = day + dt.timedelta(days=r.randint(2, 9))
            a, b = lab["delivery"]
            return f"{a}: {d:%Y-%m-%d}\n{b}: {d:%A}"
        if kind == "gift":
            msg = r.choice(GIFT_MESSAGES)
            sender = f"\nFrom: {first_name}" if first_name and r.random() < 0.6 else ""
            return f"{lab['gift']}:\n{msg}{sender}"
        if kind == "pickup_window":
            h = r.choice((8, 9, 10, 11, 12, 13, 14, 15, 16, 17))
            return f"{lab['window']}: {h}:00-{h + r.choice((2, 3, 4))}:00\nInstructions: {r.choice(self.window_notes)}"
        if kind == "app_ref":
            return f"{self.apps['ops']} ref: {alnum(r, 3)}-{r.randint(10000, 99999)}\nBatch: {day:%y%m%d}-{r.randint(1, 40):02d}"
        if kind == "order_log":
            rows = [f"{self.apps['ops']} order log", f"Received: {day:%Y-%m-%d} {r.randint(6, 22):02d}:{r.randint(0, 59):02d}"]
            values = {"Channel": ("Online Store", "Web", "Storefront"), "Packing": ("Standard", "Gift box", "Eco mailer"),
                      "Gift wrap": ("No", "No", "Yes"), "Delivery notes": tuple(self.window_notes),
                      "Warehouse": ("Main", "East", "West"), "Priority": ("Normal", "Normal", "Rush"),
                      "Insert": ("Thank-you card", "Catalog", "None"), "Box size": ("S", "M", "L"),
                      "Picked by": ("AM shift", "PM shift"), "Verified": ("Yes", "Pending")}
            for field in self.order_log_fields:
                rows.append(f"{field}: {r.choice(values[field])}")
            return "\n".join(rows)
        return f"{lab['survey'].replace('{shop}', self.vendor)}\n{r.choice(self.survey_options)}"

"""Decisive orders the real-split builders named in their derivations, by mechanism (heuristic extraction).

A derivation (bank_v3_routine/tasks/<t>/key/derivation.md) explains every mechanism the builder found, usually with
example orders. Each table row, bullet or sentence is a segment; a segment is assigned to a mechanism when it matches
that mechanism's keywords, and its order references (#123, or bare numbers that are order numbers in that task's own
pack) become named decisive orders for the mechanism. The result stays in memory: it is used only to compute how
many named orders each surface rule flags, reported as pooled counts.
"""

from __future__ import annotations

import re

import pandas as pd

# mechanism -> (must match all of these patterns)
CATEGORIES = {
    "typed_free": [r"replacement|reship|re-ship|resend|re-send|resent|warranty|reorder",
                   r"manual|typed|marked (?:as )?paid|mark(?:ed)?-as-paid|by hand|not (?:real )?money|no money|"
                   r"\bfree\b|no[- ]charge|\bn/c\b|nothing (?:was )?(?:paid|collected|charged)|no payment|staff-typed"],
    "typed_genuine": [r"phone|\bMOTO\b|terminal|invoice|wire|bank transfer|cheque|check payment|real money|genuine",
                      r"manual|typed|by hand|recorded by hand|hand-entered|hand-recorded"],
    "exchange": [r"exchang"],
    "failed_refund": [r"fail|declin|did not go through|didn't go through|error", r"refund"],
    "never_scanned": [r"(?:never|no|without (?:a|any)) (?:carrier )?(?:scan|scanned|picked up|tendered|taken|carrier event)|"
                      r"unscanned|label(?:s)? (?:printed|created|only)|pre-?transit|no carrier (?:scan|event|record)|"
                      r"never (?:in transit|delivered)"],
    "false_fulfilment": [r"(?:marked|shown|recorded|show) (?:as )?(?:fulfilled|sent|shipped|delivered)|false(?:ly)? fulfil",
                         r"never (?:shipped|sent|left)|not (?:shipped|sent)|didn't ship|did not ship|never in|wasn't in"],
    "imported": [r"import|late[- ]sync|synced? (?:late|later|days)|back-?dat|migrat|created .* after .* placed"],
    "test": [r"\btest"],
    "adjustment": [r"price (?:adjust|match)|adjustment|price protection|retro(?:active)? discount|code honou?red|"
                   r"goodwill|courtesy credit"],
    "cancel_as_refund": [r"cancel", r"refund", r"(?:not|never|without|no) (?:flag|mark|cancel|cancell)|"
                         r"never (?:flagged|marked)|only (?:as|by) (?:a )?(?:full )?refund|refunded in full before"],
    "kept": [r"\bkept\b|\bkeep\b|not (?:sent|returned|sent back)|never (?:arrived|returned|came back)|lost in transit|"
             r"did not arrive|didn't arrive|no return|without (?:a )?return|wasn't sent back"],
    "unpaid_addition": [r"post-?purchase|upsell|added after checkout|add-?on|after checkout",
                        r"declin|fail|unpaid|not paid|never (?:paid|charged|collected)|uncollected"],
    "set_components": [r"\bsets?\b|bundle|kit", r"component|piece|parent|child"],
    "invoiced": [r"invoice|net ?30|terms|partner order|collective|wholesale"],
}
CATEGORY_RE = {k: [re.compile(p, re.I) for p in v] for k, v in CATEGORIES.items()}
NEGATED = re.compile(r"not present|\(checked\)|none in (?:october|the month)|not found|no such|absent", re.I)
SEG_SPLIT = re.compile(r"\n\s*\n|\n(?=\s*[-*|]|\s*\d+\.\s)|(?<=[.;])\s+(?=[A-Z(])")
HASH_REF = re.compile(r"#\s?([A-Za-z]{0,4}-?\d{3,10}(?:-[A-Za-z]{1,3})?)")
BARE_REF = re.compile(r"(?<![\w.,$#-])(\d{4,10})(?![\w.,%]|\s*(?:orders?|lines?|refunds?|units?|customers?|rows?|"
                      r"items?|labels?|parcels?|fulfil|payments?|transactions?|days?|hours?|minutes?|states?|codes?))")


def order_keys(o: pd.DataFrame) -> dict:
    """Ways a derivation may write an order -> order id: the name, the name without '#', its digits."""
    out = {}
    for oid, name in zip(o["order_id"].astype(str), o["name"].astype(str)):
        n = name.strip()
        for k in {n, n.lstrip("#"), re.sub(r"\D", "", n)}:
            if k and len(k) >= 3:
                out.setdefault(k, oid)
    return out


def named_orders(derivation: str, o: pd.DataFrame) -> dict:
    """mechanism -> set of order ids named in segments about that mechanism."""
    keys = order_keys(o)
    out = {k: set() for k in CATEGORIES}
    for seg in SEG_SPLIT.split(derivation):
        if NEGATED.search(seg):
            continue
        cats = [c for c, pats in CATEGORY_RE.items() if all(p.search(seg) for p in pats)]
        if not cats:
            continue
        refs = set()
        for m in HASH_REF.finditer(seg):
            for k in (m.group(1), re.sub(r"\D", "", m.group(1))):
                if k in keys:
                    refs.add(keys[k])
                    break
        for m in BARE_REF.finditer(seg):
            if m.group(1) in keys:
                refs.add(keys[m.group(1)])
        for c in cats:
            out[c] |= refs
    return out

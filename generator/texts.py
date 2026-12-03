"""Generated free text for the store simulator: order notes, staff notes, refund notes, tags and support tickets.

Earlier builds could be solved by memorising a short phrase list (eleven refund notes, twelve customer notes, a few
fixed replacement shorthands, five phone-payment sentences, seven ticket texts). Everything here is built from small
grammars instead, expanded through habits. A store gets two to six staff members, each with a persistent style
(abbreviations, typos, capitalisation, punctuation, how they write order numbers, now and then another language), and
its own words for free replacements, exchanges and tags, so two stores never share one small vocabulary, and a keyword
list cannot tell a free replacement from a real payment taken by phone: that takes reading the note.

Deterministic: nothing here touches the global random module; every draw comes from the random.Random handed in.
Standard library only. No real people, brands or companies: first names are synthetic, carriers and card networks are
never named, wholesale partners are "Partner A" style labels.

Public API
    StoreVoice(r, country="US", vertical=None)
        .customer_note() -> str | None
        .staff_note(kind, ref=None, *, reason=None, require=False) -> str | None
        .refund_note(kind, *, amount=None, require=False) -> str | None
        .tag(kind) -> str | None
        .noise_tags() -> list[str]
        .conventions                      # {tag kind: this store's tag word, or None when it does not tag it}
    ticket_text(kind, r, details) -> str
    fill_ref(text, name) -> str           # fill a note made with ref=REF once order numbers are final
    date_forms(day, lang="en"), amount_forms(x, currency="USD", lang="en")   # the renderings tickets use
"""

from __future__ import annotations

import bisect
import datetime as dt
import itertools
import math
import random
import re
import zlib

REF = "{name}"  # pass as ref= while order numbers are provisional; the note then carries {name} or {num}

STAFF_KINDS = ("replacement_new", "replacement_original", "lost_label_reship", "phone_payment", "wholesale",
               "exchange_staff", "generic")
REFUND_KINDS = ("return", "damaged", "never_shipped", "adjustment", "exchange", "retry", "goodwill", "cancel",
                "store_credit", "return_fee", "kept", "lost", "shipping", "test")
# Kinds whose every note says the goods did not come back: "kept" (the customer keeps a damaged, faulty or wrong item)
# and "lost" (the parcel never arrived). A "damaged" note never says the customer kept the item: it goes on goods that
# came back damaged.
TICKET_KINDS = ("where_is_order", "charged_twice", "missing_item", "refund_not_received", "wrong_item",
                "cancel_request", "return_status", "unknown_charge", "item_damaged", "change_address")

_P0, _P1 = "\x02", "\x03"  # protected span: identifiers and amounts are never re-cased, abbreviated or typo'd
_PROT = re.compile("(\x02[^\x03]*\x03)")
_TYPOS = True  # the tests switch this off to measure structure without spelling noise


def fill_ref(text: str | None, name) -> str | None:
    """Fill a note made with ref=REF once order names are final: {name} becomes the order's name as the store shows
    it ('#1234', 'AB-1234') and {num} the name without a leading '#' ('1234', 'AB-1234')."""
    if text is None:
        return None
    name = str(name).strip()
    return text.replace("{name}", name).replace("{num}", name.lstrip("#"))


# ---------------------------------------------------------------- grammar engine
#
# A rule is a template string or a list of alternative templates. In a template:
#   {a|b|c}   one of the alternatives; "3*a" gives an alternative a base weight of 3, "{4*|x}" may say nothing
#   [x]       optional
#   <name>    another rule, or a dynamic slot (an order reference, an amount, a number...)
# Rules named H_* are expanded with the store's house habits rather than the writer's own, so each store settles
# on its own word for "free of charge" or "reship". Every choice node has a stable id (from the rule's name and
# its position), and a persona turns each node's alternatives into its own Zipf-shaped preference: a different
# favourite, a different order, some alternatives it never uses.

_DETAIL = frozenset({"ref", "amt", "item", "date", "fname", "oname"})
_EMPTY = frozenset()


class _T:
    __slots__ = ("s",)
    needs = _EMPTY

    def __init__(self, s):
        self.s = s


class _Seq:
    __slots__ = ("parts", "needs")

    def __init__(self, parts):
        self.parts = parts
        self.needs = frozenset().union(*[p.needs for p in parts]) if parts else _EMPTY


class _Ch:
    __slots__ = ("id", "alts", "w", "needs", "free")

    def __init__(self, nid, alts, w):
        self.id, self.alts, self.w = nid, alts, w
        self.free = not any(a.needs for a in alts)
        self.needs = frozenset.intersection(*[a.needs for a in alts]) if alts else _EMPTY


class _Opt:
    __slots__ = ("id", "node")
    needs = _EMPTY

    def __init__(self, nid, node):
        self.id, self.node = nid, node


class _Slot:
    __slots__ = ("name", "target", "house", "needs")

    def __init__(self, name, target):
        self.name, self.target = name, target
        self.house = name.startswith("H_")
        if target is not None:
            self.needs = target.needs
        else:
            self.needs = frozenset((name,)) if name in _DETAIL else _EMPTY


_WEIGHT = re.compile(r"(\d+(?:\.\d+)?)\*")
_RULES: dict[str, dict] = {"*": {}, "en": {}, "es": {}, "fr": {}, "de": {}}
_CACHE: dict = {}


def _rule(lang, name):
    key = (lang, name)
    node = _CACHE.get(key)
    if node is None:
        for home in (lang, "*", "en"):
            raw = _RULES[home].get(name)
            if raw is not None:
                break
        else:
            raise KeyError(f"texts: no rule <{name}> for {lang}")
        node = _compile(raw, lang if home == "*" else home, name, home)
        _CACHE[key] = node
    return node


def _has(lang, name):
    return name in _RULES[lang]


def _compile(raw, lang, name, home):
    if isinstance(raw, (list, tuple)):
        alts, ws = [], []
        for i, s in enumerate(raw):
            m = _WEIGHT.match(s)
            w = 1.0
            if m:
                w, s = float(m.group(1)), s[m.end():]
            alts.append(_parse(s, lang, f"{home}:{name}/{i}"))
            ws.append(w)
        return _Ch(zlib.crc32(f"{home}:{name}#L".encode()), alts, ws)
    return _parse(raw, lang, f"{home}:{name}")


def _parse(src, lang, key):
    pos = 0
    k = 0

    def nid():
        nonlocal k
        k += 1
        return zlib.crc32(f"{key}#{k}".encode())

    def seq(stops):
        nonlocal pos
        parts, buf = [], []

        def flush():
            if buf:
                parts.append(_T("".join(buf)))
                buf.clear()

        while pos < len(src):
            c = src[pos]
            if c in stops:
                break
            if c == "{":
                flush()
                pos += 1
                parts.append(choice())
            elif c == "[":
                flush()
                pos += 1
                i = nid()
                inner = seq("]")
                pos += 1
                parts.append(_Opt(i, inner))
            elif c == "<":
                flush()
                end = src.index(">", pos)
                name = src[pos + 1:end]
                pos = end + 1
                parts.append(_Slot(name, None if name in _DYN else _rule(lang, name)))
            else:
                buf.append(c)
                pos += 1
        flush()
        return parts[0] if len(parts) == 1 else _Seq(parts)

    def choice():
        nonlocal pos
        i = nid()
        alts, ws = [], []
        while True:
            m = _WEIGHT.match(src, pos)
            w = 1.0
            if m:
                w = float(m.group(1))
                pos = m.end()
            alts.append(seq("|}"))
            ws.append(w)
            c = src[pos]
            pos += 1
            if c == "}":
                break
        return _Ch(i, alts, ws)

    return seq("")


class _Persona:
    """Habits: a Zipf-shaped preference over every choice node, with some alternatives dropped altogether."""

    __slots__ = ("seed", "s", "drop", "verb", "spread", "drop_weighted", "_w", "_o")

    def __init__(self, seed, s=1.0, drop=0.0, verb=0.5, spread=0.3, drop_weighted=True):
        self.seed, self.s, self.drop, self.verb, self.spread = seed, s, drop, verb, spread
        self.drop_weighted = drop_weighted
        self._w, self._o = {}, {}

    def table(self, node):
        t = self._w.get(node.id)
        if t is None or len(t[0]) != len(node.alts):
            n = len(node.alts)
            rng = random.Random(self.seed * 1_000_003 + node.id)
            order = list(range(n))
            rng.shuffle(order)
            z = [0.0] * n
            top = max(node.w)
            weighted = min(node.w) != top
            for rank, i in enumerate(order):
                if weighted:  # the grammar set these weights: wobble them, never drop the heaviest
                    if self.drop and self.drop_weighted and node.w[i] < top and rng.random() < self.drop:
                        continue
                    z[i] = node.w[i] * math.exp(0.8 * self.s * rng.gauss(0.0, 1.0))
                    continue
                if rank and self.drop and rng.random() < self.drop:
                    continue
                z[i] = node.w[i] / (rank + 1) ** self.s
            last = max(i for i, v in enumerate(z) if v > 0)
            t = (z, list(itertools.accumulate(z)), last)
            self._w[node.id] = t
        return t

    def pick(self, node, r, avail):
        z, cum, last = self.table(node)
        if node.free:
            i = bisect.bisect_right(cum, r.random() * cum[-1])
            return i if i < len(z) and z[i] > 0 else last
        ok = [a.needs <= avail for a in node.alts]
        zz = [v if g else 0.0 for v, g in zip(z, ok)]
        if not any(zz):
            zz = [v if g else 0.0 for v, g in zip(node.w, ok)]
            if not any(zz):
                return None
        x = r.random() * sum(zz)
        pick = None
        for i, v in enumerate(zz):
            if v > 0:
                pick = i
                x -= v
                if x < 0:
                    break
        return pick

    def p_opt(self, nid):
        p = self._o.get(nid)
        if p is None:
            u = random.Random(self.seed * 7_919 + nid).random()
            p = min(0.95, max(0.05, self.verb + (u - 0.5) * 2 * self.spread))
            self._o[nid] = p
        return p


_FLAT = _Persona(0, s=0.0, drop=0.0, verb=0.5, spread=0.0)  # tickets: base weights only, a new writer every time


class _Ctx:
    __slots__ = ("r", "who", "house", "lang", "avail", "v", "seen", "voice")

    def __init__(self, r, who, lang, avail=_EMPTY, v=None, house=None, voice=None):
        self.r, self.who, self.lang, self.avail = r, who, lang, avail
        self.v = v if v is not None else {}
        self.house = house or who
        self.seen = set()
        self.voice = voice


def _expand(node, ctx, out):
    cls = node.__class__
    if cls is _T:
        out.append(node.s)
    elif cls is _Seq:
        for p in node.parts:
            _expand(p, ctx, out)
    elif cls is _Ch:
        i = ctx.who.pick(node, ctx.r, ctx.avail)
        if i is not None:
            _expand(node.alts[i], ctx, out)
    elif cls is _Opt:
        if node.node.needs <= ctx.avail and ctx.r.random() < ctx.who.p_opt(node.id):
            _expand(node.node, ctx, out)
    elif node.target is not None:
        if node.house:
            who, ctx.who = ctx.who, ctx.house
            _expand(node.target, ctx, out)
            ctx.who = who
        else:
            _expand(node.target, ctx, out)
    else:
        _DYN[node.name](ctx, out)


def _mentions(node, _memo={}):
    """Every detail slot that may appear anywhere under node (optional branches included)."""
    key = id(node)
    got = _memo.get(key)
    if got is None:
        cls = node.__class__
        if cls is _T:
            got = _EMPTY
        elif cls is _Seq:
            got = frozenset().union(*[_mentions(p) for p in node.parts]) if node.parts else _EMPTY
        elif cls is _Ch:
            got = frozenset().union(*[_mentions(a) for a in node.alts])
        elif cls is _Opt:
            got = _mentions(node.node)
        elif node.target is not None:
            got = _mentions(node.target)
        else:
            got = frozenset((node.name,)) if node.name in _DETAIL else _EMPTY
        _memo[key] = got
    return got


def _say(ctx, rule):
    out = []
    _expand(_rule(ctx.lang, rule), ctx, out)
    return "".join(out)


# ---------------------------------------------------------------- dynamic slots

_NAMES = (
    "Maya", "Theo", "Priya", "Jonah", "Lena", "Marco", "Aisha", "Nora", "Felix", "Rosa", "Imani", "Kenji", "Sofia",
    "Elio", "Hana", "Ruby", "Omar", "Tessa", "Dario", "Mila", "Jules", "Ines", "Caleb", "Zara", "Owen", "Leila",
    "Miles", "Ava", "Rafael", "Nadia", "Isaac", "Willa", "Tomas", "June", "Amir", "Clara", "Desmond", "Yara",
    "Hugo", "Esme", "Malik", "Greta", "Ravi", "Lucia", "Bram", "Noor", "Simone", "Callum", "Freya", "Mateo", "Iris",
    "Kofi", "Wren", "Anika", "Silas", "Talia", "Ezra", "Marisol", "Pablo", "Celeste", "Arlo", "Beatriz", "Dev",
    "Maren", "Joaquin", "Livia", "Cyrus", "Opal", "Rhea", "Soren", "Vivian", "Kai", "Lorena", "Ansel", "Mirela",
    "Tobias", "Ada", "Idris", "Paloma", "Linnea", "Cosmo", "Anya", "Bodhi", "Elsa", "Gideon", "Harriet", "Ilan",
    "Juno", "Keziah", "Lucan", "Mabel", "Nico", "Odette", "Pia", "Quinn", "Remy", "Saoirse", "Thea", "Uma",
    "Vera", "Wesley", "Ximena", "Yusuf", "Zelda", "Benji", "Carmen", "Dina", "Eamon", "Fern", "Gus", "Hazel",
    "Indira", "Jasper", "Kira", "Lars", "Mina", "Ned", "Olive", "Pedro", "Rosie", "Sami", "Tilly", "Ugo", "Vida",
)

_VARIANTS = {  # scales of sizes or variants; each size can be written a few ways
    "apparel": ((("XS",), ("S", "small"), ("M", "medium"), ("L", "large"), ("XL",)),
                (("0",), ("2",), ("4",), ("6",), ("8",), ("10",), ("12",))),
    "home_textiles": ((("Twin",), ("Full",), ("Queen", "queen"), ("King", "king")), (("Hand",), ("Bath",), ("Sheet",))),
    "outdoor": ((("20L",), ("28L",), ("35L",)), (("Black",), ("Olive",), ("Sand",), ("Navy",)),
                (("S",), ("M",), ("L",), ("XL",))),
    "supplements": ((("30 servings", "30s"), ("60 servings", "60s")), (("60 count", "60ct"), ("120 count", "120ct"))),
    "skincare": ((("50 ml", "50ml"), ("150 ml", "150ml")), (("15 ml", "15ml"), ("30 ml", "30ml"))),
    "coffee": ((("12 oz", "12oz"), ("2 lb", "2lb")), (("whole bean",), ("ground",))),
    "pet": ((("4 lb",), ("12 lb",), ("24 lb",)), (("Small", "S"), ("Large", "L")), (("S",), ("M",), ("L",))),
    "kitchen": ((("8 in", "8 inch"), ("10 in", "10 inch"), ("12 in", "12 inch")),),
    "jewelry": ((("5", "size 5"), ("6", "size 6"), ("7", "size 7"), ("8", "size 8"), ("9", "size 9")),
                (("16 in",), ("18 in",)), (("Gold",), ("Silver",))),
    "garden": ((("Small", "small"), ("Medium", "medium"), ("Large", "large")),),
}
_VARIANTS_ANY = ((("S", "small"), ("M", "medium"), ("L", "large"), ("XL",)), (("the smaller one",), ("the bigger one",)))

_DAMAGE = {
    "apparel": ("torn", "ripped seam", "stained", "snagged", "hole in it", "broken zipper", "seam split"),
    "home_textiles": ("torn", "stained", "frayed", "hole in it", "seam split", "pulled threads"),
    "outdoor": ("torn", "broken buckle", "zipper broke", "ripped strap", "seam split", "bent frame"),
    "supplements": ("leaking", "seal broken", "lid cracked", "tub crushed", "powder everywhere", "dented tin"),
    "skincare": ("leaking", "pump broken", "bottle cracked", "seal broken", "jar cracked", "lid off"),
    "coffee": ("bag split", "beans everywhere", "dented", "cracked carafe", "chipped mug", "bag torn"),
    "pet": ("bag ripped", "torn", "crushed", "stuffing out", "seam split", "bag split"),
    "kitchen": ("dented", "chipped", "warped", "scratched", "handle loose", "cracked lid"),
    "jewelry": ("bent", "clasp broke", "stone loose", "chain snapped", "scratched", "kinked chain"),
    "garden": ("cracked", "shattered", "chipped", "bent", "broken in two", "glaze chipped"),
}
_DAMAGE_ANY = ("cracked", "dented", "torn", "broken", "crushed", "scratched")


def _prot(s):
    return f"{_P0}{s}{_P1}"


def _value(key):
    def slot(ctx, out):
        if key in ctx.v:
            ctx.seen.add(key)
            out.append(_prot(ctx.v[key]))
    return slot


def _pick(options):
    def slot(ctx, out):
        out.append(ctx.r.choice(options))
    return slot


def _vertical(ctx):
    return ctx.voice.vertical if ctx.voice is not None else None


def _sizes(ctx, out, which):
    if "sz" not in ctx.v:
        scale = ctx.r.choice(_VARIANTS.get(_vertical(ctx), _VARIANTS_ANY))
        ctx.v["sz"] = [ctx.r.choice(group) for group in ctx.r.sample(scale, 2)]
    out.append(ctx.v["sz"][which])


def _damage(ctx, out):
    out.append(ctx.r.choice(_DAMAGE.get(_vertical(ctx), _DAMAGE_ANY)))


def _fmt_id(kind):
    def slot(ctx, out):
        style = ctx.voice.id_styles.get(kind, 0) if ctx.voice is not None else 0
        out.append(_ID_FORMATS[kind][style % len(_ID_FORMATS[kind])](ctx.r))
    return slot


_ID_FORMATS = {
    "inv": (lambda r: f"INV-{r.randint(1001, 4999)}", lambda r: f"{r.randint(1001, 3999)}",
            lambda r: f"W{r.randint(10001, 19999)}", lambda r: f"26-{r.randint(101, 999)}",
            lambda r: f"INV{r.randint(20001, 29999)}", lambda r: f"#{r.randint(501, 1999)}"),
    "po": (lambda r: f"PO-{r.randint(1000, 99999)}", lambda r: f"{r.randint(4000000, 4999999)}",
           lambda r: f"P{r.randint(1000, 9999)}", lambda r: f"{r.randint(10000, 89999)}"),
    "chk": (lambda r: f"{r.randint(1001, 9899)}", lambda r: f"{r.randint(10001, 29999)}"),
    "claim": (lambda r: f"CLM-{r.randint(100000, 999999)}", lambda r: f"{r.randint(1000000000, 9999999999)}",
              lambda r: f"C{r.randint(10000, 99999)}"),
    "rma": (lambda r: f"R{r.randint(10000, 99999)}", lambda r: f"RMA-{r.randint(1000, 9999)}",
            lambda r: f"{r.randint(100000, 999999)}", lambda r: f"RT{r.randint(1000, 9999)}"),
}


def _unit(ctx, out):
    r = ctx.r
    roll = r.random()
    if roll < 0.4:
        out.append(f"{r.randint(1, 24)}{r.choice('ABCDEFGH')}")
    elif roll < 0.8:
        out.append(str(r.randint(101, 2420)))
    else:
        out.append(f"{r.randint(1, 9)}{r.choice('ABCD')}")


def _gate(ctx, out):
    r = ctx.r
    out.append(str(r.randint(100, 9999)) + r.choice(("", "", "", "#", "*")))


def _heart(ctx, out):
    out.append(ctx.r.choice(("<3", "<3", "xo", ":)", ":-)", "xoxo")))


def _sep(ctx, out):
    out.append(ctx.v.get("sep") or " - ")


def _myorder(ctx, out):
    mode = ctx.v.get("mode", "number")
    needs = ctx.v.get("issue_needs", _EMPTY)
    rule = "myorder." + mode
    if (mode == "forgot" and ("item" in needs or "item" in ctx.seen)) or \
            (mode == "charge" and ("amt" in needs or "amt" in ctx.seen)):
        rule += "_date"
    _expand(_rule(ctx.lang, rule), ctx, out)


_TICKET_DAMAGE = {  # what a customer says the item was
    "apparel": ("torn", "ripped", "stained", "snagged", "damaged"),
    "home_textiles": ("torn", "stained", "frayed", "ripped", "damaged"),
    "outdoor": ("torn", "ripped", "broken", "damaged", "scuffed"),
    "supplements": ("leaking", "crushed", "cracked", "open", "spilled everywhere"),
    "skincare": ("leaking", "cracked", "broken", "open", "smashed"),
    "coffee": ("split open", "crushed", "dented", "cracked", "chipped"),
    "pet": ("ripped open", "torn", "crushed", "damaged", "split"),
    "kitchen": ("dented", "chipped", "warped", "scratched", "cracked", "bent"),
    "jewelry": ("bent", "broken", "scratched", "tarnished", "snapped"),
    "garden": ("cracked", "shattered", "chipped", "broken", "smashed"),
}


def _ticket_damage(ctx, out):
    words = _TICKET_DAMAGE.get(ctx.v.get("vertical"), ("damaged", "broken", "ruined", "in bad shape", "busted", "wrecked"))
    out.append(ctx.r.choice(words))


_DYN = {
    "tdmg_v": _ticket_damage,
    "ref": _value("ref"),
    "amt": _value("amt"),
    "item": _value("item"),
    "date": _value("date"),
    "oname": _value("oname"),
    "fname": _value("fname"),
    "myorder": _myorder,
    "name": _pick(_NAMES),
    "n": _pick(("2", "3", "3", "4", "5", "5", "6", "7", "8", "9", "10", "12", "14")),
    "n2": _pick(("2", "2", "2", "3", "3", "4")),
    "nwk": _pick(("2", "2", "3", "3", "4")),
    "terms": _pick(("15", "30", "30", "30", "45", "60")),
    "last4": lambda ctx, out: out.append(_prot(f"{ctx.r.randrange(10000):04d}")),
    "auth": lambda ctx, out: out.append(_prot("".join(ctx.r.choice("ABCDEFGHJKLMNPQRSTUVWXYZ0123456789") for _ in range(6)))),
    "inv": _fmt_id("inv"),
    "po": _fmt_id("po"),
    "chk": _fmt_id("chk"),
    "claim": _fmt_id("claim"),
    "rma": _fmt_id("rma"),
    "unit": _unit,
    "gate": _gate,
    "heart": _heart,
    "sep": _sep,
    "sz_a": lambda ctx, out: _sizes(ctx, out, 0),
    "sz_b": lambda ctx, out: _sizes(ctx, out, 1),
    "vdmg": _damage,
}


# ---------------------------------------------------------------- surface habits: tidying, case, abbreviations, typos

_TIDY = (
    (re.compile(r"\s+"), " "),
    (re.compile(r" +([,.;!?)]|:(?![-)(DP]))"), r"\1"),
    (re.compile(r"\( +"), "("),
    (re.compile(r"\(\s*\)"), ""),
    (re.compile(r"(?<!\.)\.\.(?!\.)"), "."),
    (re.compile(r"([?!])\.(?!\.)"), r"\1"),
    (re.compile(r"\s*[,;]\s*-\s+"), " - "),
    (re.compile(r"\s+-\s*[,;]\s*"), " - "),
    (re.compile(r",\s*([.,;])"), r"\1"),
    (re.compile(r";\s*([.,;])"), r"\1"),
    (re.compile(r"\s-\s+-\s"), " - "),
    (re.compile(r"\b(?:order|ord|Order|Ord)\s+(?=\x02(?:order|ord|pedido|commande|Bestellung))"), ""),
    (re.compile(r"\s+"), " "),
)
_LEAD = re.compile(r"^(?:[\s,;:/|]|-(?!>)|–)+")
_TRAIL = re.compile(r"(?:[\s,;:/|]|(?<!-)-|–)+$")


def _tidy(text):
    for rx, rep in _TIDY:
        text = rx.sub(rep, text)
    text = _LEAD.sub("", text)
    return _TRAIL.sub("", text).strip()


_CONTRACT = ((re.compile(r"\b([Dd])e el\b"), r"\1el"), (re.compile(r"\b([Aa]) el\b"), r"\1l"))


def _spanish(text):
    for rx, rep in _CONTRACT:
        text = rx.sub(rep, text)
    return text


def _map_free(text, fn):
    parts = _PROT.split(text)
    for i in range(0, len(parts), 2):
        if parts[i]:
            parts[i] = fn(parts[i])
    return "".join(parts)


def _unprot(text):
    return text.replace(_P0, "").replace(_P1, "")


def _recase(text, mode):
    if mode == "lower":
        return _map_free(text, str.lower)
    if mode == "upper":
        return _map_free(text, str.upper)
    parts = _PROT.split(text)
    head = parts[0]
    if not head:
        return text
    if mode == "sentence" and head[0].isalpha():
        parts[0] = head[0].upper() + head[1:]
    elif mode == "lowstart" and head[0].isalpha():
        word = head.split(" ", 1)[0]
        if not (len(word) > 1 and word.isupper()):
            parts[0] = head[0].lower() + head[1:]
    return "".join(parts)


_ABBR = {
    "en": {
        "customer": ("cust", "cx", "cus"), "order": ("ord", "ordr"), "please": ("pls", "plz"),
        "thanks": ("thx", "tks"), "thank you": ("ty", "thx"), "with": ("w/",), "without": ("w/o",),
        "because": ("bc", "b/c", "cuz"), "received": ("rec'd", "recvd", "rcvd"), "package": ("pkg", "pckg"),
        "packages": ("pkgs",), "tracking": ("trk", "trkg"), "message": ("msg",), "information": ("info",),
        "about": ("abt", "re"), "regarding": ("re", "re:"), "damaged": ("dmg", "dmgd"),
        "replacement": ("repl", "rplcmt"), "shipping": ("shpg", "ship"), "shipped": ("shpd", "shipd"),
        "address": ("addr", "add."), "approved": ("appr'd", "approvd", "ok'd"), "confirmed": ("conf", "cnfmd"),
        "warehouse": ("wh", "whse"), "returned": ("rtnd", "ret'd"), "return": ("rtn", "ret"),
        "refund": ("rfnd", "ref"), "refunded": ("rfnd", "refd"), "exchange": ("exch", "xchg"),
        "invoice": ("inv",), "payment": ("pmt", "pymt"), "paid": ("pd",), "account": ("acct",),
        "request": ("req",), "quantity": ("qty",), "before": ("b4",), "tomorrow": ("tmrw", "tmw"),
        "okay": ("ok", "k"), "credit card": ("CC", "cc"), "credit": ("cr",), "approximately": ("approx", "~"),
        "minutes": ("mins",), "photos": ("pics",), "pictures": ("pics",), "delivered": ("dlvd", "deliv'd"),
        "delivery": ("dlvry", "deliv"), "original": ("orig", "og"), "second": ("2nd",), "first": ("1st",),
        "manager": ("mgr",), "management": ("mgmt",), "left voicemail": ("lvm", "LVM"),
        "as soon as possible": ("asap", "ASAP"), "following up": ("f/u",), "follow up": ("f/u",),
        "signature": ("sig",), "international": ("intl",), "express": ("exp",), "something": ("smth", "sth"),
        "and": ("&", "+"), "business days": ("bus. days", "bd"), "approval": ("appr",), "checked": ("chkd",),
        "number": ("no.", "num"), "today": ("tdy",), "message us": ("msg us",),
    },
    "es": {
        "cliente": ("clte", "cte"), "pedido": ("ped.", "pdo"), "por favor": ("porfa", "pf", "x fa"),
        "que": ("q",), "por": ("x",), "también": ("tmb", "tb"), "dirección": ("dir.",), "teléfono": ("tel.",),
        "gracias": ("grax", "gxs"), "número": ("núm.", "no."), "devolución": ("dev.",),
    },
    "fr": {
        "client": ("clt",), "cliente": ("clte",), "commande": ("cmd", "cde"), "s'il vous plaît": ("svp", "stp"),
        "pour": ("pr",), "avec": ("avc",), "téléphone": ("tél", "tel"), "remboursement": ("rembt", "rbt"),
        "aujourd'hui": ("auj", "ajd"), "beaucoup": ("bcp",), "numéro": ("n°", "num"),
    },
    "de": {
        "kunde": ("Kd.", "Kd"), "kundin": ("Kdn.", "Kd."), "bestellung": ("Best.", "Bestllg."),
        "nummer": ("Nr.",), "ohne berechnung": ("o.B.",), "telefon": ("Tel.",), "kostenlos": ("kostenl.",),
        "lieferung": ("Lief.",), "rechnung": ("Rg.", "RE"), "erhalten": ("erh.",), "zurück": ("zur.",),
    },
}
_CASUAL = {
    "please": ("pls", "plz"), "thanks": ("thx",), "thank you": ("ty", "thx"), "you": ("u",), "your": ("ur",),
    "with": ("w/",), "and": ("&", "n"), "before": ("b4",), "birthday": ("bday", "b-day"),
    "as soon as possible": ("asap",), "tomorrow": ("tmrw",), "because": ("bc", "cuz"), "okay": ("ok",),
}


def _abbr_table(rng, source, level, p_lo=0.5):
    """A writer's own abbreviation habits: which words they shorten, to what, and how reliably."""
    table = {}
    for word, alts in source.items():
        if rng.random() < level:
            table[word] = (rng.choice(alts), rng.uniform(p_lo, 1.0))
    if not table:
        return None
    keys = sorted(table, key=len, reverse=True)
    rx = re.compile(r"(?<![\w'/])(" + "|".join(re.escape(k) for k in keys) + r")(?![\w'/])", re.I)
    return rx, table


def _abbreviate(text, comp, r):
    if comp is None:
        return text
    rx, table = comp

    def sub(m):
        w = m.group(0)
        alt, p = table[w.lower()]
        if r.random() >= p:
            return w
        if w[0].isupper() and alt[:1].islower():
            return alt[0].upper() + alt[1:]
        return alt

    return _map_free(text, lambda s: rx.sub(sub, s))


_UK = (
    (re.compile(r"\bcolor"), "colour"), (re.compile(r"\bColor"), "Colour"), (re.compile(r"\bneighbor"), "neighbour"),
    (re.compile(r"\bfavorite"), "favourite"), (re.compile(r"\bmom\b"), "mum"), (re.compile(r"\bMom\b"), "Mum"),
    (re.compile(r"\bapartment\b"), "flat"), (re.compile(r"\bzip code\b"), "postcode"), (re.compile(r"\bcanceled"),
    "cancelled"), (re.compile(r"\bpackage\b"), "parcel"), (re.compile(r"\bPackage\b"), "Parcel"),
    (re.compile(r"\bgray\b"), "grey"), (re.compile(r"\bmail\b"), "post"),
)


def _dialect(text, dialect, r):
    if dialect != "uk":
        return text

    def fn(s):
        for rx, rep in _UK:
            if r.random() < 0.9:
                s = rx.sub(rep, s)
        return s

    return _map_free(text, fn)


_NEAR = {
    "a": "qwsz", "b": "vghn", "c": "xdfv", "d": "serfcx", "e": "wsdr", "f": "drtgvc", "g": "ftyhbv", "h": "gyujnb",
    "i": "ujko", "j": "huikmn", "k": "jiolm", "l": "kop", "m": "njk", "n": "bhjm", "o": "iklp", "p": "ol",
    "q": "wa", "r": "edft", "s": "awedxz", "t": "rfgy", "u": "yhji", "v": "cfgb", "w": "qase", "x": "zsdc",
    "y": "tghu", "z": "asx",
}
_MISSPELL = {
    "received": ("recieved", "recived"), "address": ("adress", "addres"), "definitely": ("definately",),
    "separate": ("seperate",), "until": ("untill",), "tomorrow": ("tommorow", "tomorow"), "occurred": ("occured",),
    "disappointed": ("dissapointed", "disapointed"), "which": ("wich",), "the": ("teh", "th"), "and": ("adn", "nad"),
    "package": ("pakage", "packge"), "delivery": ("delivry", "devlivery"), "because": ("becuase", "becasue"),
    "receipt": ("reciept",), "believe": ("beleive",), "really": ("realy",), "their": ("there",), "it's": ("its",),
    "you're": ("your",), "than": ("then",), "apartment": ("appartment",), "guarantee": ("garantee",),
    "immediately": ("immediatly",), "wrapped": ("wraped",), "wrapping": ("wraping",), "shipping": ("shiping",),
    "shipped": ("shiped",), "tracking": ("traking",), "possible": ("possable",), "anniversary": ("aniversary",),
    "birthday": ("birthay", "bithday"), "christmas": ("chrismas", "xmas"), "please": ("plese", "pleae"),
    "order": ("oder", "orer"), "refund": ("refun", "refudn"), "charged": ("chagred",), "twice": ("twise",),
    "damaged": ("damged", "dammaged"), "arrived": ("arived",), "missing": ("mising",), "exchange": ("exhange",),
    "customer": ("cusomer", "customr"), "neighbor": ("nieghbor", "neighbour"), "doorbell": ("door bell",),
    "replacement": ("replacment", "replacemnt"), "warranty": ("waranty",), "confirmed": ("confimed",),
    "verified": ("verifed",), "terminal": ("termnial",), "invoice": ("invoce",), "wholesale": ("wholsale",),
    "returned": ("retuned",), "cancel": ("cancle",), "cancelled": ("canceld",), "canceled": ("cancled",),
    "garage": ("garge",), "porch": ("proch",), "thank": ("thnak", "thak"), "would": ("woudl",),
    "know": ("kow",), "what": ("waht",), "have": ("ahve", "hve"), "with": ("wiht", "whit"),
}
_WORDRX = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)?")


def _mangle(w, rate, r):
    if r.random() >= rate:
        return w
    alts = _MISSPELL.get(w.lower())
    if alts and r.random() < 0.7:
        a = r.choice(alts)
        return a[0].upper() + a[1:] if w[0].isupper() else a
    if len(w) < 4 or w.isupper():
        return w
    i = r.randrange(1, len(w) - 1)
    op = r.random()
    if op < 0.38:
        return w[:i] + w[i + 1] + w[i] + w[i + 2:]
    if op < 0.62:
        return w[:i] + w[i + 1:]
    if op < 0.80:
        return w[:i] + w[i] + w[i:]
    c = w[i].lower()
    if c in _NEAR:
        n = r.choice(_NEAR[c])
        return w[:i] + (n.upper() if w[i].isupper() else n) + w[i + 1:]
    return w


def _typos(text, rate, r):
    if rate <= 0 or not _TYPOS:
        return text
    return _map_free(text, lambda s: _WORDRX.sub(lambda m: _mangle(m.group(0), rate, r), s))


def _ending(text, p_period, r):
    if not text or text[-1] in ".!?)" or r.random() >= p_period:
        return text
    if text.endswith(_P1) or text[-1].isalnum():
        return text + "."
    return text


# ---------------------------------------------------------------- English grammars: customer notes

_RULES["en"].update({
    "cn": ["33*<cn_short>", "27*<cn_drop>", "13*<cn_gift>", "8*<cn_q>", "7*<cn_thanks>", "12*<cn_req>"],
    # the head of the distribution: the box people fill in with nothing much
    "cn_short": [
        "40*n/a", "22*N/A", "18*none", "16*Thank you!", "12*Thanks!", "10*no", "9*-", "8*Leave at door",
        "7*Ring doorbell", "7*Gift", "6*na", "6*Leave at front door", "6*Thank you", "5*Please leave at back door",
        "5*Leave on porch", "5*.", "4*nothing", "4*No notes", "4*Back door", "4*Front porch", "3*Thanks",
        "3*Side door", "3*Call on arrival", "3*Knock please", "3*Please don't ring the bell", "3*Gift wrap please",
        "3*No receipt please", "2*Fragile", "2*ASAP please", "2*Happy birthday!", "2*Merry Christmas!", "2*x",
        "2*ok", "2*Leave by garage", "2*Leave in mailbox", "2*Porch", "2*thx", "2*ty", "2*None thanks", "2*No",
        "Garage", "Mailroom", "Front desk", "Leave with doorman", "Please hurry", "Love you guys", "Can't wait!",
        "So excited!", "Ship fast please", "Gift!", "for my mom", "Its a gift", "Do not bend", "Leave behind gate",
        "Text me when here", "Doorbell broken - knock", "Back porch please", "Thank u", "no thank you", "Nope",
        "nothing thanks", "Leave at side gate", "Leave in garage", "Knock loud", "Don't knock", "Call me",
        "Text on arrival", "Leasing office", "Concierge", "Leave at back", "Side porch", "Ring bell",
    ],
    "cn_drop": [
        "4*<pls>{leave|drop|put} {it |the package |the box |the order |}<loc>[<why>]<thx>",
        "2*{If no one is home|If I'm not home|If nobody answers|When no one's home|If we're out}, {please |pls |}{leave|put} it <loc><thx>",
        "2*{Please|Pls|Kindly|} {do not|don't|DO NOT} leave {at|on} the {front door|porch|front step|stoop|curb|mailbox}{|, <why_not>}<thx>",
        "2*{Please|Pls|} {ring the doorbell|ring the bell|knock on the door|knock|buzz the intercom|text me|call me|ring the gate bell} {when delivered|on delivery|when you drop it off|when it arrives|}<thx>",
        "{Gate|gate|Building|Front door|Lobby|Entry} code {is |}<gate>[{,|.|;} {then|and} <loc>]<thx>",
        "{Apt|Apartment|Unit|Suite|Ste} <unit>{ -|,|.} {buzzer|intercom|the buzzer|the call box} {is broken|doesn't work|not working|is out}{,|.} {please |pls |}{call|text|knock|call me} {on arrival|when here|when you arrive|instead}",
        "{Deliver|Please deliver|Drop off|Please drop off} {to|at} {the |}{back|side|rear|garage|basement} {door|entrance}[<why>]<thx>",
        "{Leave|Please leave} {with|at} {the |}{front desk|concierge|leasing office|mailroom|reception|doorman|security desk|building manager}<thx>",
        "{Leave|Please leave} with {my |the |}neighbor {in|at} {#|unit |apt |}<unit> if {I'm not home|no answer|nobody's home|I'm out}",
        "{Dog|Big dog|Dogs|We have a dog|Friendly dog} {in yard|in the yard|in backyard|inside}{ -|,|.} {please |pls |}{don't open the gate|leave outside the gate|leave at the gate|don't go in the back}",
        "{Baby sleeping|Baby naps in the afternoon|Newborn at home|Night shift worker|I work nights}{,|.| -} {please |pls |}{don't|do not} {ring|knock|ring the bell|knock loudly}<thx>",
        "{Packages|Things} {keep getting|get|have been} stolen {from|off} {the|my|our} {porch|front step|doorstep}{,|.| -} {please |pls |}{leave|put} it <loc>",
        "{Put|Leave|Place} {it |}{behind|under|next to|beside|inside} the {planter|bench|gate|screen door|storm door|grill|recycling bin|potted plant|rocking chair|side gate}[<why>]<thx>",
        "{Please|Pls} {hide|tuck} {it|the box} {behind|under} {something|the bushes|a chair|the bench|the mat} {so it's not visible|out of sight|from the street}",
        "{Deliver|Delivery} {after|before} <time_s> {if possible|please|pls|}{|, nobody home {before|until} then}",
        "{Business|Office|Work} address{,|.| -} {open|we're open|someone's here} {<time_s> to <time_s>|Mon-Fri|weekdays|9-5}",
        "{I'll|I will} be {away|traveling|out of town|on vacation} {until|till|through} {next week|the <dom>|the weekend|<wday>}{,|.| -} {please |}{leave it <loc>|ship it after that|hold it till I'm back|leave it <loc>, thanks}",
        "{Rural|Long|Gravel} {driveway|road|drive}{,|.| -} {leave|drop} {at|by} {the mailbox|the end of the driveway|the barn|the shed|the gate|the second house|the blue house}",
        "{House|Home} is the {blue|white|yellow|grey|red brick|green} {one|house} {with|w/} {the|a} {red door|porch swing|big tree|fence|flag|basketball hoop}",
        "{Use|Please use} the {side|back|alley|garage|rear} {entrance|gate|door}{, front|. Front|; front} {door|steps} {is |are |}{blocked|under construction|not used|icy}",
        "{Text|Call|Please text|Please call} {me |}{when|before} {delivering|you deliver|it arrives|you arrive|dropping off}<thx>",
        "{Leave|Put} {it |}{in|inside} {the |}{parcel locker|package box|lockbox|delivery box|cooler|screened porch}{| on the porch| by the door}<thx>",
        "{Ring|Knock} {twice|loud|hard|and leave it}{ -|,|.} {hard of hearing|we're upstairs|doorbell is quiet|I'm in the back}",
        "{3rd|2nd|Top|Ground|4th} floor{,|.| -} {elevator|no elevator|stairs on the left|walk up}[{,|.} <loc>]",
        "{Please|Pls} {put|leave} {it |}{in|under} the {mailbox|mail slot|carport|awning} {if it fits|if possible|so it stays dry}",
    ],
    "pls": ["6*", "4*Please ", "3*please ", "2*Pls ", "pls ", "Could you ", "Can you ", "Kindly "],
    "loc": [
        "{at|by|on} the {back|side|front|garage|kitchen|basement|patio|rear} door",
        "on the {porch|back porch|side porch|front step|back step|deck|patio}", "by the garage", "in the garage",
        "{behind|by|next to} the {gate|planter|bench|trash cans|bins|grill}", "{at|in} the {mailroom|front office|leasing office|lobby}",
        "{with|at} the front desk", "inside the {screen|storm|front} door", "under the {mat|bench|awning|carport}",
        "{at|by} the {side|back} gate", "{in|on} the {mailbox|package box|parcel box}",
    ],
    "why": [
        ", {thanks|thank you|ty}", " - {it's|its} {safer|out of sight|covered} there",
        " {because|bc|as} {it rains a lot|it's covered|the front isn't safe|packages get taken|nobody uses the front}",
        " {so|so that} {it doesn't get wet|nobody takes it|my dog doesn't get it|it's out of the sun}",
    ],
    "why_not": ["{packages|things} get stolen", "it's not safe", "{it gets|they get} {wet|soaked|rained on}",
                "{our|my} dog {chews|gets into} everything", "front door isn't used"],
    "thx": ["7*", ". Thank you!", ". Thanks!", " thanks", " - thanks!", ", thank you", ". Thx", " ty", "!! thank you",
            ". Much appreciated", " <heart>", ". Thanks so much!", ". God bless", " thx!", ". Thank you so much"],
    "time_s": ["5pm", "5 pm", "6pm", "noon", "3pm", "4:30", "10am", "9 am", "6:00", "4pm", "2:00 pm", "11am"],
    "wday": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "monday", "friday",
             "Fri", "Sat", "Mon"],
    "dom": ["15th", "20th", "3rd", "10th", "28th", "1st", "22nd", "12th", "5th", "18th"],
    "cn_gift": [
        "4*{Happy|happy|HAPPY} {birthday|bday|Birthday|30th|40th|50th|21st|anniversary|Anniversary|Mother's Day|Father's Day|Valentine's Day|graduation|retirement} <to_name>{!|!!|!!!|.|} {Love|love|Love you|xo|xoxo|Love always|With love|Hugs|Cheers|From}{,|} <from_name>",
        "3*{This is a|It's a|Its a|This order is a|Order is a} gift{,|.| -|} {please |pls |}{don't|do not|no need to} {include|put|send} {the |a |}{receipt|prices|price tag|invoice|packing slip|pricing}[ in the box]<thx>",
        "2*{Gift for|For|Present for|Surprise for|A surprise for} {my |}<rel>{ -|,} {please |pls |}{no receipt|no prices|gift wrap if you can|hide the prices|include a gift receipt|wrap it nicely}<thx>",
        "2*{Can you|Could you|Please|Would you} {include|add|put|write} {a note|a card|a gift note|a little card|this on the card}{:|,| -} <gift_msg>",
        "{Merry Christmas|Happy Holidays|Happy Hanukkah|Happy New Year|Happy Easter|Congrats|Congratulations|Get well soon|Welcome home|Thinking of you|Thank you|Happy housewarming} <to_name>{!|!!|.|} {From|Love|Love,|xo|-} <from_name>[ <heart>]",
        "{Please |pls |}gift wrap{ if possible| if you can|| please|, thank you}[{. |, |}{It's|It is} for {my |}<rel>]",
        "{Surprise|Shh it's a surprise|Surprise gift}{!|,|.} {Please |pls |}{don't|do not} {call|text|email} {the recipient|her|him|them|the house}",
        "{Sending|Shipping|This goes} to {my |}<rel>{,|.} {please |}{make it look nice|no invoice|no promo flyers|include gift receipt}",
    ],
    "to_name": ["5*<name>", "Mom", "Dad", "mom", "Grandma", "Nana", "sis", "babe", "love", "bestie", "Auntie <name>",
                "Uncle <name>", "<name> and <name>"],
    "from_name": ["6*<name>", "<name> & <name>", "your sister", "Mom", "Mom and Dad", "<name> and the kids",
                  "everyone at work", "your favorite cousin", "us", "the gang", "Grandma"],
    "rel": ["mom", "Mom", "dad", "sister", "brother", "wife", "husband", "girlfriend", "boyfriend", "daughter", "son",
            "grandma", "grandpa", "best friend", "coworker", "boss", "aunt", "nephew", "niece", "teacher",
            "neighbor", "mother in law", "partner", "fiance", "friend <name>", "sister <name>"],
    "gift_msg": [
        "Happy birthday <to_name>, love <from_name>", "Congrats on the new job!", "So proud of you",
        "Enjoy! - <from_name>", "Love you to the moon", "Happy anniversary my love", "Welcome to the world little one",
        "Thinking of you <to_name>", "Merry Xmas from <from_name>", "Cheers to 30 years!", "Get well soon <to_name>",
        "You deserve it!", "For the new place - <from_name>", "Happy retirement!", "Thank you for everything",
        "Happy birthday from <from_name>", "To <to_name>, with love", "Break a leg!",
    ],
    "cn_q": [
        "{Is|is} this the {new|newer|updated|same|old} {color|version|style|formula|design|one}{?|??| as last time?}",
        "{Will|Can|Could} this {ship|arrive|get here|be delivered} {by|before} {<wday>|the <dom>|Christmas|the weekend|next week|my trip|the holidays|Mother's Day}{?|??|? Need it for a {party|trip|birthday|event}}",
        "{Does|Do} {this|it|the size|the medium|these} {run|fit} {small|big|large|true to size|tts}{?|??}[ {I'm usually|I usually wear|normally} a {S|M|L|small|medium|large|6|8|10}]",
        "{Can I|Is it possible to|Could I} {still |}{change|switch|swap} {the|my} {size|color|address|shipping|order} {after ordering|if needed|before it ships|to a medium|to the blue}{?|??}",
        "{Is|is} {there|their} {a |any |}{warranty|guarantee|return window|discount for next time|sample included|gift receipt option} {on this|with this|}{?|??}",
        "{When|when} {will|does} {it|this|my order} {ship|go out|be sent}{?|??}[ {Thanks|thx|Thank you}]",
        "{Can you|Could you|can u} {ship|send} {this|it} {with|together with} my {other|last|earlier} order{?| please?| from {this morning|yesterday|last week}?}",
        "{Did|did} my {code|discount|coupon|promo} {apply|go through|work}{?|??}[ {It|it} {didn't|did not} show {at checkout|on the total}]",
        "{Is this|is this} {the|a} {refill|bundle|set|2 pack|full size|travel size}{?|??}",
        "{Are|are} {these|they|the items} {gift wrapped|in a box|in a gift box|wrapped}{?|??}",
        "{How long|how long} {does|will} {shipping|delivery|it} take to {Alaska|Hawaii|my area|a PO box}{?|??}",
    ],
    "cn_thanks": [
        "{Thank you|Thanks|Thx|thank u|Ty} {so much|very much|a lot|} {for|for the} {fast shipping|quick shipping|great service|help|lovely packaging|handwritten note|last order|quick reply|sample}{!|!!|.|}",
        "{Love|love|Loved|LOVE} {your|ur} {stuff|products|brand|store|packaging|shop}{!|!!|.|}[ {Keep it up|Thanks|xo|<heart>|:)}]",
        "{3rd|4th|5th|Second|Third|2nd|Tenth|Another|Yet another} order{,|!|.} {still|and still|} {obsessed|in love|loving it|a fan}{!|!!|}",
        "{Thanks|Thank you} {again|so much|} {:)|!|<heart>|!!}",
        "{Keep up the good work|You guys rock|You're the best|Best customer service ever|Big fan}{!|!!|.}",
        "{My|my} {friend|sister|mom|coworker} {recommended|told me about} you{!|.|}[ {Excited|So excited|Can't wait} to try{!|}]",
    ],
    "cn_req": [
        "{Please|Pls|Can you|Could you} {double box|bubble wrap|pack {it |}carefully|pack well}{| - it's fragile| - fragile| - last one broke| please|, thanks}<thx>",
        "{No|Please no|Minimal|Less} {plastic|packaging|paper|filler|peanuts}{ please|| if possible|, trying to reduce waste}<thx>",
        "{Need|I need|We need} {this|it} by {<wday>|the <dom>|the weekend|next week|Christmas} {if possible|if you can|please|- it's a gift|for a {party|trip|birthday}}",
        "{Please|Pls} {ship|send} {asap|ASAP|quickly|as soon as you can|fast}[ - {birthday is <wday>|leaving for a trip|it's a gift|need it for an event|going on vacation}]",
        "{Please|Pls|Can you} {include|add|throw in} {samples|a sample|some samples|stickers|a catalog|a gift receipt|a sample of the new {scent|flavor|color}}{| if you have any| :)| please}",
        "{Please|Pls} {hold|don't ship} {until|till|after} {the <dom>|next week|<wday>|I'm back}[{,|.| -} {I'm|im} {traveling|away|moving}]",
        "{I|i} {accidentally|mistakenly} {ordered|picked} the wrong {size|color|one}{,|.| -} {can you|could you|please} {switch|change} {it |}to {a |the |}{M|L|S|medium|large|small|blue|black|grey|other one}{?|.|}",
        "{Please|Pls} {use|send in} {plain|discreet|unbranded} {packaging|box|mailer}{| - it's a surprise| - gift|, thanks}",
        "{Don't|Do not|Please don't} {need|send|include} {a |the |}{receipt|paper invoice|catalog|flyer|bag}{|, trying to save paper| thanks}",
        "{Can|Could} {you|u} {write|put} {a |}{name|note} on the {box|card|label}{?|}",
        "{Combine|Please combine|Ship together} {with|w/} my {other|earlier|previous} order{| from today| from yesterday| if possible}<thx>",
        "{Signature|Sig} {required|please|needed}{|, expensive item| - had one stolen before}",
        "{Same|same} {address|shipping} as {last time|my last order|before}{| thanks|!}",
        "{Billing|billing} {address|addy} is my {old|work|parents'} {one|address}{, ship to the {new|home} one|. Ship to home}",
    ],
})


# ---------------------------------------------------------------- English grammars: staff notes

_RULES["en"].update({
    "cust": ["8*cust", "4*customer", "2*cx", "client", "she", "he", "they", "buyer"],
    "custo": ["8*cust", "4*customer", "2*cx", "client", "her", "him", "them"],
    "custn": ["8*cust", "4*customer", "2*cx", "client", "buyer"],
    "role": ["ops", "the owner", "mgmt", "CS lead", "team lead", "supervisor", "head of cs", "the manager"],
    # house words: each store settles on its own few
    "H_free": ["n/c", "N/C", "no charge", "NC", "FOC", "free of charge", "no chg", "0.00", "comp", "comped",
               "comp'd", "courtesy", "on us", "no cost", "complimentary", "goodwill", "not charged", "free",
               "at no charge", "zero charge", "no cost to cust", "0 charge", "nothing charged", "no $"],
    "H_rsn": ["RS", "reship", "re-ship", "resend", "re-send", "replacement", "repl", "new one", "dup", "redo",
              "make good", "reshipment", "2nd shipment", "replacement order", "repl order", "sub", "do-over",
              "resent order", "re-ship order", "replace"],
    "H_exch": ["exchange", "exch", "swap", "EXCH", "size swap", "XCHG", "even exchange", "switch", "trade"],
    "rsv": ["resent", "reshipped", "RS'd", "re-sent", "sent new", "replaced", "sent another", "sent replacement",
            "re-shipped", "shipped again", "sent again", "sent a new one"],
    "reason_any": ["4*<r_lost>", "3*<r_dmg>", "2*<r_wrong>"],
    "r_lost": ["lost", "lost in transit", "lost by carrier", "carrier lost it", "never arrived", "never rec'd",
               "not received", "NR", "MDNR", "marked delivered not rec'd", "marked delivered but never got it",
               "stolen from porch", "porch theft", "tracking stuck", "no movement on tracking", "stuck in transit",
               "pkg missing", "WISMO", "returned to sender", "RTS", "undeliverable", "delivered to wrong address",
               "went to the wrong house", "presumed lost", "INR", "lost - claim filed", "no scans in <n> days",
               "tracking dead"],
    "r_dmg": ["damaged", "dmg", "damaged in transit", "arrived damaged", "arrived broken", "broken", "box crushed",
              "crushed", "smashed", "<vdmg>", "<vdmg>", "dented", "defective", "faulty", "DOA", "stopped working",
              "busted", "water damage", "box soaked"],
    "r_wrong": ["wrong item", "wrong size sent", "wrong color sent", "mispick", "picked wrong", "missing piece",
                "missing item", "short shipped", "empty box", "<n2> pcs missing", "wrong variant",
                "our mistake - wrong item", "packing error", "sent the wrong one"],
    "reason_s_any": ["4*<rs_lost>", "3*<rs_dmg>", "2*<rs_wrong>"],
    "rs_lost": ["lost", "NR", "MDNR", "RTS", "lost pkg", "WISMO", "stolen", "INR", "MIA", "never arrived", "lost in transit"],
    "rs_dmg": ["dmg", "broken", "crushed", "dmg'd", "defect", "<vdmg>", "damaged", "DOA"],
    "rs_wrong": ["mispick", "wrong item", "missing", "wrong size", "short ship", "missing pc"],
    "rx_extra": [
        "{no need to return|don't need it back|told <custo> to keep {it|the damaged one}|<custn> keeping {it|the old one}}",
        "{claim filed|filed claim} {w/|with} carrier", "{photos|pics} {on file|rec'd|in email}",
        "{upgraded|bumped} {shipping|to express|to 2-day}", "{2nd|second} time {this happened|for this cust}",
        "{approved by|ok'd by|per} <role>", "<custn> {very|super} {upset|nice about it|understanding}",
        "{please|pls} {pack|box} {extra well|carefully|double box}",
    ],

    "replacement_new.explicit": [
        "3*<H_free> <H_rsn> for <ref>[<sep><reason>]",
        "3*<H_rsn> for <ref><sep><reason><sep><H_free>",
        "2*{Replacement|Replacing|Resend of|Reship of|Re-send for|New shipment for} <ref> {(<reason>)|- <reason>|, <reason>}{,|.| -} {no charge to <custo>|<cust> not charged|<H_free>|not charging <custo>|didn't charge <custo>|no payment taken}",
        "2*<reason> on <ref><sep>{sending|sent} {a new one|a replacement|another|a fresh one} {at no charge|free of charge|<H_free>|on us|at no cost to <custo>}",
        "2*{Free|No-charge|N/C|Complimentary|Courtesy|Warranty|No cost} {replacement|reship|resend} {for|of} <ref>[<sep><reason>][<sep><rx_extra>]",
        "{Marked as paid|Marked paid|Mark paid|Paid manually|Manual payment entered} {to release it|so it ships|to close the draft|}<sep>{nothing collected|no money taken|n/c|nothing actually charged|<cust> not charged}<sep>{replacement|RS|resend} for <ref>",
        "{Replacement|Reship|Resend} {for|of} <ref>{,|.| -} {<cust> never got it|<cust> never received it|carrier lost it|arrived damaged|<reason>}{.|,} {No charge|Not charging|Free of charge|Nothing charged|On us}[<sep><rx_extra>]",
        "{Sending|Sent} {replacement|a replacement|a new one|another} {for|to replace} <ref> {free of charge|at no charge|<H_free>|no charge}[ - <reason>]",
        "<cust> {called|emailed|wrote in|messaged us|reached out|chatted in} {re|about|regarding} <ref>{ -|,} <reason>{,|.|;} {<rsv>|sending new|new one out} <H_free>",
        "{Warranty|Under warranty|Warranty claim|Defect claim}{,|:| -} {replacement for|replacing|swapped} <ref>{, no charge|. No charge| (n/c)| - <H_free>|}",
        "{This is|This order is|Order is} a {free|no charge|n/c|no-cost|complimentary} {replacement|resend|reship} {for|of} <ref>",
        "<reason><sep><H_rsn> {of|for} <ref><sep>{not billed|not charged|no charge|n/c|nothing owed}",
        "<cust> {phoned|called|rang} {re|about} <ref>{ -|,} <reason>{.|,} {no card charged|card not charged|nothing charged to card|didn't run a card}{,|;} {<H_rsn>|replacement} {sent|out}",
        "{phone|call} from <custo>{:| -} {box empty|never arrived|arrived broken|<reason>}{,|;} {sending|sent} {another|a replacement} for <ref> <H_free>",
        "{no payment taken|no card run|not charged to card|card not charged}{ -|,} {replacement|resend|<H_rsn>} for <ref>",
        "{marked|mark} as paid {manually|by hand}{ - no card| - card not charged|, nothing taken}{ -|,} {RS|replacement|resend} <ref>",
        # without the original's number
        "2*<H_free> <H_rsn><sep><reason>[<sep><rx_extra>]",
        "{phone|call} from <custo>{:| -} {box empty|never arrived|arrived broken}{,|;} {sending|sent} another <H_free>",
        "{no card charged|card not run|didn't charge the card}{ -|,} {replacement|resend|<H_rsn>}[<sep><reason>]",
        "{Free|No-charge|Complimentary|Courtesy} {replacement|reship|resend}<sep><reason>",
        "{Replacement|Resend|Reship}{,|.| -} <custn> {never got the first one|got a broken one|was sent the wrong item}{.|,} {No charge|Not charged|<H_free>}",
        "{Marked paid|Manual payment entered} {so it ships|to release it}{ -|,|.} {nothing collected|not charged|<H_free>}{,|;} {replacement|resend}",
    ],
    "replacement_new.terse": [
        "4*<H_rsn> <ref>", "3*<H_free>", "3*<H_free> <H_rsn>", "3*<H_rsn> <ref> <H_free>", "2*<H_free> x<n2>",
        "2*<ref> <reason_s><sep><H_rsn>", "2*<H_rsn>", "<H_rsn><sep><reason_s>", "<H_free><sep><ref>",
        "<H_rsn> <ref> (<reason_s>)", "<reason_s> <H_rsn>", "<H_rsn> 4 <ref>", "re <ref> <H_rsn>",
        "<H_rsn> - <H_free>", "<ref> - <H_free>", "<H_free> (<reason_s>)", "<H_rsn> {x<n2>|<n2>x}",
        "<H_free> <H_rsn> <ref>", "<reason_s><sep><H_free>", "<H_free> {repl|RS|resend}",
    ],
    "replacement_new.indirect": [
        "sent another one, <cust> never got {the first|the 1st|the original|it|the first one}",
        "{warranty swap|warranty|swap}, see <ref>",
        "{2nd|second} box out, {1st|first} one {MIA|never showed|went missing|is lost|disappeared}",
        "<cust> said {the box was empty|it came broken|the lid was cracked|it never came|porch pirates got it|it never showed up|it arrived smashed|it was the wrong one}{ -|,|.} {sent new|new one out|shipping again|sent another|sending again}",
        "per {call|email|chat}, {shipping again|sending again|re-sending|sending another}[<sep>see <ref>]",
        "{redo|do-over} - see <ref>",
        "{making it right|fixing this one|sorting it out|taking care of it}{ -| for| re} <ref>",
        "dup ship for <ref>",
        "{same as|copy of|dupe of|clone of} <ref>{,|.| -} {cust never got it|didn't arrive|arrived broken|carrier issue}",
        "{follow-up|follow up|f/u} to <ref>[<sep>{cust emailed photos|pics on file|tracking dead|claim open}]",
        "{sending|sent} again {bc|because|since|as} {the carrier|the courier|the post office|the driver} {lost|ate|misplaced|mangled|crushed} the {first|1st|last} one",
        "{should have|should've} arrived last week{.|,} {another going out|sending another|new one out}",
        "{claim open w/ carrier|carrier claim filed|claim filed}, {<custn> gets a new one meanwhile|not waiting on it, sent new|sent new in the meantime}",
        "{goodwill|good will|courtesy} - {see|ref|re} <ref>",
        "<custn> {kept|is keeping|can keep} the {broken|damaged|wrong} one, {this is the redo|new one here|this replaces it}",
        "{original|orig|og} {never made it|went missing|came damaged}[ (<ref>)]",
        "{see|ref|re:} <ref> - {lost|damaged|wrong item|never arrived}",
        "{per|as per} <role>{,|:} {ship another|send another|send a new one}[ for <ref>]",
        "{nothing to collect|nothing owed|no balance due} - {see|re} <ref>",
        "{first|1st} one {never came|got lost|was broken}, {this one's on us|this one is on the house|this is the fix}",
        "{took|got} a {call|phone call} from <custo>, {first one|the original} {never came|was broken|went missing}{,|;} {sorted|sent another|another one out}",
        "{per|after} {phone call|call w/ cust}{,|:} {another one out|sending again}[ - see <ref>]",
    ],

    "replacement_original.explicit": [
        "3*<reason><sep>{replacement|resend|reship|new one} {sent|shipped|out} {on|as|in|via} <ref><sep><H_free>",
        "3*{Replaced|Reshipped|Resent|Replacement created|Replacement sent|Sent replacement} {on|as|-|in|w/} <ref>{| at no charge| (n/c)| free of charge| - no charge to <custo>| <H_free>}",
        "2*<cust> {never received|didn't get|never got|reported damage on|sent photos of damage on} this {order|one|pkg|package|box}{.|,|;} {New one|Replacement|Reship|Resend} {on|as|is|=} <ref>{, <H_free>|. No charge.| - <H_free>|}",
        "2*{Carrier|Courier|The post office|The driver} {lost|damaged|crushed|misdelivered} this<sep><rsv> <ref> <H_free>",
        "{Lost|Damaged|Missing} {in transit|on delivery|in the mail}{ -|,|.} {replacement|new one|reship} {went out|is going out|shipped} {as|on|under} <ref> {at no charge|no charge|free|on us}",
        "{Claim|Carrier claim} {filed|opened}[ <claim>]{;|,|.| -} {replacement|reship} <ref> {at no charge|n/c|<H_free>|free}",
        "{WISMO|INR|MDNR|NR} {-|>|->|>>} <rsv> <ref> <H_free>",
        "<reason><sep><H_rsn> <ref><sep>{no charge|not charged|n/c|nothing taken}",
        "2*<reason><sep>{<rsv>|replacement sent|new one out} <H_free>",
        "{Replaced|Reshipped|Resent} {at no charge|free of charge|<H_free>}{ -|,} <reason>",
    ],
    "replacement_original.terse": [
        "4*<H_rsn> <ref>", "3*<reason_s><sep><H_rsn> <ref>", "3*-> <ref>", "2*see <ref>", "2*<rsv> <ref>",
        "2*<ref> <H_free>", "replaced <ref>", "{repl|RS|resent|reshipped} {as|on|=} <ref>", "<reason_s> > <ref>",
        "<H_free> <H_rsn> <ref>", "<reason_s>{,| -} <ref> {<H_free>|out}", "2*<reason_s><sep><rsv>",
        "<reason_s> - <H_free> <H_rsn>", "<rsv> <H_free>",
    ],
    "replacement_original.indirect": [
        "<cust> emailed, box never came{.|,} new one going out {today|this am|now}[ <ref>]",
        "{see|check|ref} <ref> for the {redo|new one|resend|fix}",
        "{handled|sorted|taken care of|resolved}{ -|,|:} <ref>",
        "{pkg|box|parcel} {MIA|missing|gone}, <ref> {covers it|is the fix|replaces it}",
        "{dmg|damaged|broken} - {fixed|resolved|handled} {via|w/|with} <ref>",
        "{claim filed|carrier claim open}{,|;} <custn> {taken care of|sorted|looked after}[ (<ref>)]",
        "{per|after} {call|email|chat}{,|:} {another went out|we sent another|shipped another}[ - <ref>]",
        "{original|this one} {never made it|didn't make it|got lost|showed up broken}{,|.|;} {see|look at|ref} <ref>",
        "<cust> {will|can} keep {it|the broken one|this one} if it {turns up|shows up|arrives}{,|.} {new one sent|we sent another}[ <ref>]",
        "{dup|duplicate|second} {shipment|box} {created|made|sent}[<sep><ref>]",
        "{nothing owed|no extra charge|no new charge} on the {resend|new one|second box}[ <ref>]",
        "{making it right|made it right}{ -|,} {sent another|another one out}",
        "{phone call|called} from <custo>{:| -} {never got it|box empty|broken on arrival}{,|;} {<rsv>|replacement} <ref> {<H_free>|no card charged|card not charged}",
        "<cust> {phoned|called} {in|} - {never got it|it came broken}{,|;} {another sent|resent}{, no charge to card|, nothing charged|}",
    ],

    "lost_label_reship": [
        "3*label never {scanned|picked up|tendered|got a first scan|got an acceptance scan}[ by {carrier|the carrier|the driver|pickup}]<sep>{resent|reshipped|sent again|new order|<rsv>} {on|as|-|in|w/} <ref>",
        "3*no {carrier scan|acceptance scan|movement|first scan|pickup scan} after <n> {days|business days|bus. days}<sep>{resent|RS|new pkg|reshipped|sent new} <ref>",
        "2*{tracking|trk|status} still {'label created'|label created|pre-shipment|pre-transit|awaiting pickup|shipping label created} after {a week|<n> days|<n> bus. days|<n> days+}{ -|,|.} {reshipped|resent|sent new|<rsv>} <ref>",
        "2*{missed pickup|pickup missed|driver never came|not picked up|skipped by pickup}{,|;| -} {new label|relabeled|new label made} {+|and|&} {new order|reship|resend} <ref>",
        "{pkg|box|parcel} {never left|never made it out of|still sitting at|stuck at} {our dock|the warehouse|wh|the dock|the 3PL}{??|?|.|!} {resent|RS|reshipped} <ref>",
        "carrier {says|claims|confirmed} {never tendered|never received it|no record of pickup|it was never handed over}{ ->| >|,|:} <ref>",
        "{voided old label|old label voided|cancelled the label|label voided}{,|;|.} {sent again|reshipped|resent|new one out} <ref>",
        "{lost before it shipped|lost at wh|lost in our wh|lost in the warehouse|misplaced at the dock}{,|;| -} <H_rsn> <ref>",
        "{first|1st|orig|original} {label dead|label never used|shipment never moved|label never activated}{.|,| -} {<H_rsn>|replacement sent|sent again} <ref>[ <H_free>]",
        "{never shipped|didn't ship|never went out} {per|according to} {tracking|carrier|the 3PL}{,|;} {resent|reshipped|new order} <ref>",
        "{scan|tracking} {issue|problem}{ -|:} {label|pkg} {never|wasn't} {picked up|collected}{.|,} {sent|shipping} {a new one|again|another} {as|on} <ref>",
        "{reshipped|resent|sent again|RS} <ref>{ -|,|.} {label|parcel|box} {never left|never got scanned|was never collected}",
        "2*label never {scanned|picked up|got scanned}{ -|,|;} {resent|reshipped|sent again|new one out}",
        "no {pickup|carrier} scan {after|in} <n> days{,|;| -} {sent a new one|reshipped|<rsv>}[ <H_free>]",
    ],

    "phone_payment": ["7*<pp_plain>", "3*<pp_decoy>"],
    "pp_plain": [
        "3*phone order<sep>{CC|card|cc|payment} {on terminal|run on terminal|charged on terminal|keyed in|taken over phone|through virtual terminal|keyed manually}",
        "3*{pd|paid} {by phone|over the phone|via phone|on the phone}[<sep>{card ending <last4>|cc ending <last4>|ending <last4>|auth ok|approved|<auth_s>}]",
        "2*MOTO[ - card over phone][<sep>{approved|<auth_s>|ok}]",
        "2*{called in|phoned in|call-in order|phone-in}, {CC|card|cc} charged[ in full]",
        "2*phone order {pd|paid} in full",
        "2*{took|ran|keyed} {card|payment|cc|the card} {over the phone|by phone|on the call|on the terminal}[ - {approved|went through|auth ok|all good}]",
        "<custn> {prefers|wanted|likes} to order by phone<sep>{paid|pd} {by card|w/ card|in full|on terminal}",
        "{ordered|order taken} by phone<sep>{payment|pmt} {taken|rec'd|received|processed|captured} {on terminal|manually|via card reader|on the reader}",
        "{card|cc} {declined|wouldn't go through} online, {took|ran|charged} it by phone{ instead| ok| - approved|}",
        "{elderly|older|regular|returning} {cust|customer}, {not comfortable ordering online|doesn't like ordering online|has trouble with the website|can't use the site|prefers not to order online} - {paid|pd} by phone",
        "manual {card|cc} {payment|charge} {via|on} {terminal|vterm|virtual terminal|the card machine}[<sep><auth_s>]",
        "phone {sale|order}[<sep>{receipt|rcpt} {emailed|sent|texted}]",
        "{paid|pd} {by|w/} {card|cc|debit card|credit card} on {call|the phone|phone}{, receipt {sent|emailed}|}",
        "call-in{.|,| -} {charged|ran} {card|cc} {ending <last4>|<last4>|x<last4>} {for full amount|in full|for total|for the order}",
        "{order|ord} {placed|taken} {by|over} phone {for|by} <custo>{, paid|. Paid|; pd} {in full|by card|on terminal}",
        "{payment|pmt} {by phone|phone} - {approved|auth'd|ok}{|, card ending <last4>|, x<last4>}",
        "{tel|phone} order, {paid|pd} {by card|w/ cc}",
        "{called|rang} to {order|place an order|reorder}{,|.| -} {card|cc} {taken|run|charged}{| in full| for total}",
        "{showroom|studio} {phone|call} order{,| -} {paid|pd} {on terminal|on the reader}",
    ],
    "auth_s": ["auth <auth>", "auth code <auth>", "appr <auth>", "approval <auth>"],
    # free replacements that mention a call, a card or "paid" although no money moved
    "replacement_new.call": [
        "2*<cust> {phoned|called|rang} {re|about} <ref>{ -|,} <reason>{.|,} {no card charged|card not charged|nothing charged to card|didn't run a card}{,|;} {<H_rsn>|replacement} {sent|out}",
        "2*{phone|call} from <custo>{:| -} {box empty|never arrived|arrived broken|<reason>}{,|;} {sending|sent} {another|a replacement} for <ref> <H_free>",
        "{no payment taken|no card run|not charged to card|card not charged}{ -|,} {replacement|resend|<H_rsn>} for <ref>",
        "{marked|mark} as paid {manually|by hand}{ - no card| - card not charged|, nothing taken}{ -|,} {RS|replacement|resend} <ref>",
        "{Marked as paid|Marked paid|Paid manually|Manual payment entered} {to release it|so it ships|to close the draft|}<sep>{nothing collected|no money taken|n/c|nothing actually charged|<custn> not charged}<sep>{replacement|RS|resend} for <ref>",
        "{phone|call} from <custo>{:| -} {box empty|never arrived|arrived broken}{,|;} {sending|sent} another <H_free>",
        "{no card charged|card not run|didn't charge the card}{ -|,} {replacement|resend|<H_rsn>}[<sep><reason>]",
        "{took|got} a {call|phone call} from <custo>, {first one|the original} {never came|was broken|went missing}{,|;} {sorted|sent another|another one out}",
        "{per|after} {phone call|call w/ cust}{,|:} {another one out|sending again}[ - see <ref>]",
        "{paid|pd}? {no|nope} - {free|n/c|no charge} {resend|replacement|<H_rsn>}[ for <ref>]",
        "{called|phoned} <custo> {back|}{,|;} {confirmed|checked} {address|addr}{,|;} {<H_rsn>|replacement} {out|sent} <H_free>[ <ref>]",
        "<cust> {called|phoned} {in|} - {never got it|it came broken|wrong item}{,|;} {no charge|<H_free>}{,|;} {mark paid|marked paid} {so it ships|to release it}",
    ],
    "replacement_original.call": [
        "2*{phone call|called} from <custo>{:| -} {never got it|box empty|broken on arrival}{,|;} {<rsv>|replacement} <ref> {<H_free>|no card charged|card not charged}",
        "<cust> {phoned|called} {in|} - {never got it|it came broken}{,|;} {another sent|resent}{, no charge to card|, nothing charged|}[ <ref>]",
        "{took a call|phone call} {re|about} this {one|order|pkg}{ -|:} <reason>{,|;} {<H_rsn>|replacement} <ref>[ <H_free>]",
        "{called|phoned} <custo>{,|;} {<rsv>|replacement sent} <ref>{,| -} {card not charged again|no new charge|nothing charged}",
        "{paid|pd} {once|already} on this order{ -|,} {the resend|the replacement|<ref>} {is|was} <H_free>",
        "{phone call|called} from <custo>{:| -} {never got it|box empty}{,|;} {<rsv>|replacement sent} {<H_free>|no card charged}",
    ],
    "pp_decoy": [
        "<cust> called re {a lost pkg|lost pkg|a missing pkg|WISMO|<reason_s>}[ on <ref>]{,|;| -} {paid for|bought|added} {an upgrade|express shipping|a 2nd one|another|an extra} {by phone|over the phone|on the phone}",
        "{not a|NOT a} {replacement|reship|resend|freebie|comp|warranty swap}{ -|,|:} <cust> paid {full price|in full|for this one} {by phone|over the phone|on terminal}",
        "{reorder|re-order} after {a lost|a stolen|a damaged|the lost|the stolen} {pkg|package|item}[ (<ref>)]{,|;| -} <cust> paid {this time|for it|in full}",
        "{same as|repeat of|copy of|reorder of} <ref>, {paid|pd|charged} by phone",
        "{n/c|no charge|FOC|free} {on shipping|shipping only|for shipping}{,|;| -} {item|items|order|rest} {paid|pd} {by phone|by card on phone|on terminal}",
        "{comp'd|comped|waived} {shipping|ship fee|the shipping} only{ -|,|;} {card|cc} charged for {the item|the order|the rest|everything else}",
        "{2nd|second} one {as a gift|for her sister|for his dad|for a friend}[<sep>{first|1st} one {fine|arrived ok|was great}]{ -|,|.} {paid|pd} {over phone|by phone|on terminal}",
        "<cust> {lost|misplaced|broke|wore out} {theirs|the first one|her old one|his old one|the one from last year}, {buying|bought|ordering} another{ -|,|.} {paid|pd} by phone",
        "{resend|reship|replacement}? {no|nope|No} - new order, {card charged|cc charged|paid in full|paid by phone}",
        "called about {lost pkg|missing pkg|delivery|tracking}[ (<ref> {delivered fine|turned up|was at neighbor's|showed up after all})]{,|;|.} {ordered|added|bought} {extra|another|more|a 2nd}, {charged card|card run|paid by phone}",
        "{replacement part|replacement {lid|strap|cover|filter|cord|blade}|spare {lid|strap|part}} {ordered|bought|purchased} by phone, {paid|pd|charged}",
        "{exchange|swap} {declined|not possible|past window}{,|;} <cust> {bought|purchased} {the other size|new size|a new one} {by phone|over the phone}{ -|,} {paid|pd}",
        "{out of warranty|warranty expired|past warranty}{,|;| -} <cust> paid for {a new one|replacement|another} by phone",
        "{was|first} {comped|comp'd|n/c} {last time|before}[ (<ref>)]{ -|,|;} this one {paid|pd} {by phone|over phone|in full}",
        "{resend|reship|RS} {request|asked} {denied|not needed} - {item|pkg} {found|delivered}{,|;} <cust> {ordered|bought} {another|more} {anyway|too}, {paid|pd} by phone",
    ],

    "wholesale": [
        "3*{Net|NET|net} <terms>[<sep>{inv|invoice|INV|Inv} <inv>]",
        "3*PO <po>[<sep>{net|Net|NET} <terms>]",
        "2*{wholesale|ws|WS|B2B|trade|stockist} {acct|account|order}[<sep>{invoice sent|invoiced|inv sent|terms|on terms}]",
        "2*{Partner A|Partner B|Partner C|Partner D|Partner E} {reorder|restock|opening order|order|seasonal order}[<sep>{net <terms>|invoice to follow|terms per agreement|PO <po>}]",
        "{boutique|stockist|retailer|shop|store} {reorder|restock|order|opening order}{, | - |; }{invoiced|inv <inv>|net <terms>|terms|PO <po>}",
        "{invoice|inv|INV} <inv> {sent|emailed|issued}[<sep>{due|payable} {in 30 days|net <terms>|on receipt|in 15 days}]",
        "{tax exempt|resale cert on file|resale cert rec'd|reseller permit on file}[<sep>{net <terms>|PO <po>|inv <inv>}]",
        "{payment|pmt} {terms|due} <terms> days[<sep>{inv|invoice} <inv>]",
        "{wholesale|ws|trade} {pricing|price list|price} {applied|50% off retail|tier 2|tier 1|keystone}[<sep>{invoice|inv} {to follow|sent}]",
        "{pay|payment} {by|via} {wire|bank transfer|ACH|check|cheque} {on invoice|per terms|net <terms>}[<sep>{inv|invoice} <inv>]",
        "{check|cheque|chk} {#|no.} <chk> {expected|to follow|in the mail|promised}{| per buyer| per email}",
        "{min order|MOQ|case pack} {met|ok}[<sep>{net <terms>|PO <po>}]",
        "{ship|deliver} to {store|shop|warehouse|DC} {address|location}{,|;} {bill|invoice} to {HQ|head office|accounts payable|AP}",
        "{AP|Accounts payable|Buyer} {contact|email} {on file|updated}[<sep>{inv|invoice} <inv>]",
        "{draft|draft order} {converted|sent} {for|to} {wholesale|trade|stockist} {buyer|acct|client}[<sep>net <terms>]",
        "{trade|wholesale|ws} {customer|acct} {since|from} {last year|spring|the trade show}{,|;} {net <terms>|terms as usual|usual terms}",
        "{show order|trade show order|market order}[<sep>{net <terms>|PO <po>}]",
        "{reorder|restock} - {same as last time|usual assortment|top sellers|bestsellers}[<sep>{PO <po>|net <terms>}]",
        "{invoice|inv} {to|for} {AP|accounts|the buyer}{,|;} {terms|net} <terms>",
        "{case|carton|pallet} {qty|order|quantities}[<sep>{net <terms>|PO <po>|inv <inv>}]",
        "{opening order|first order} {for|from} {a new|new} {stockist|retailer|account|shop}[<sep>{net <terms>|<terms>-day terms|PO <po>}]",
    ],

    "exchange_staff": [
        "3*{exchange|exch|EXCH|swap|size swap|color swap|even exchange|even exch|<H_exch>} for <ref>[<sep><swap>]",
        "2*<swap><sep>{orig|original|og|from} <ref>[<sep>{waiting on return|return label sent|return in transit|sent before return rec'd|return rec'd}]",
        "2*<custn> {returning|sending back} {the|her|his|their} <sz_a>{,|;| -} {sending|we send|we're sending} {the |}<sz_b>[<sep>see <ref>]",
        "{no charge|n/c|even} {exchange|exch|swap}[{,|;} see <ref>]",
        "{sent|sending} {the |}<sz_b> {ahead of the return|before the return {arrives|comes back|is rec'd}|before we get theirs back|without waiting for the return}[<sep><ref>]",
        "{exchange|swap|<H_exch>} {per email|per call|per chat|per cust request|requested by cust}[<sep><ref>]",
        "{diff|difference|price diff} {waived|covered|n/a}{,|;| -} {straight swap|even swap|same price}",
        "{replaces|in place of|instead of} <ref> {(wrong size)|(too small)|(too big)|- fit issue|- didn't fit|(color)}",
        "<swap>{,|;| -} {no charge|n/c|even swap|same price}",
        "{manual|hand-made|staff} {exchange|swap|exch} {order|ord}[ for <ref>][<sep><swap>]",
        "{size|fit} {issue|problem} on <ref>{,|;| -} {sent|shipping} <sz_b>",
        "2*<H_exch><sep><swap>",
    ],
    "swap": ["size <sz_a> {to|->|for|>} <sz_b>", "<sz_a> -> <sz_b>", "<sz_a> > <sz_b>",
             "{too small|runs small}, going up {a size|one size|to <sz_b>}", "{too big|runs big}, going down {a size|one size|to <sz_b>}",
             "{didn't fit|wrong fit}, swapping to <sz_b>",
             "{color|colour} swap", "{diff|different} {color|colour|size}", "<sz_a> for <sz_b>", "{swap|switch} to <sz_b>"],

    "generic": [
        "3*{address|addr|shipping address|ship addr} {verified|confirmed|checked|ok}[<sep>{w/ <custo>|via email|by phone|per call}]",
        "3*{fraud|risk} {check|review|screen} {passed|cleared|ok|done}[<sep>{AVS mismatch ok|billing confirmed|cust verified|ID confirmed}]",
        "2*{high risk|medium risk|risk} {flag|alert|warning} {reviewed|checked|looked at}{ -|,|:} {ok to ship|fine|cleared|legit|good to go}",
        "3*<cust> {called|emailed|asked} {re|about} {sizing|fit|the size chart|which size|length|measurements}[<sep>{recommended|suggested|told her|told him} {size up|true to size|size down|TTS}]",
        "2*{split shipment|split ship|ship in 2|partial ship|2 boxes} {ok|approved|fine} {per|by} <custo>",
        "2*{upgraded|bumped} to {express|2-day|priority|overnight}[ - {courtesy|our mistake|delay on our end|vip|late dispatch}]",
        "2*{vip|VIP|repeat cust|loyal cust|top cust} - {add|added|include|tossed in} {sample|samples|a sample|a freebie|handwritten note|thank you card|sticker}",
        "2*{hold|HOLD|on hold} {for|pending} {address check|addr confirmation|cust reply|payment review}[<sep>{cleared|released|ok now|resolved}]",
        "<cust> asked about {restock|restock date|back in stock date|preorder|the new color}[<sep>{told|said} {2-3 wks|next month|no ETA yet|end of month}]",
        "{gift|GIFT} - {no prices|no invoice|no receipt} in box[<sep>{gift note added|card incl|wrapped}]",
        "{PO box|P.O. box|po box} - {checked|confirmed} {ok|fine} {w/|with} {<custo>|carrier}",
        "{do not|DO NOT|don't} ship {before|until} {the <dom>|monday|next week|<cust> confirms|payment clears}",
        "{combine|combined|ship together} {w/|with} {next|other|previous|second} order[ per <custo>]",
        "{apt|unit|suite} {# missing|number missing|# added} - {fixed|updated|corrected} {per <custo>|after call|from email}",
        "<custn> {moving|moved} - {confirmed|verified} new {addr|address}",
        "{rush|RUSH|urgent} - {bday|birthday|event|wedding|trip} {sat|this weekend|fri|next week}",
        "{billing|bill} {name|address} {differs|different} - {verified|ok|confirmed w/ <custo>}",
        "{lvm|left voicemail|LVM|left vm} re {address|addr|sizing|backorder|delay}",
        "<custn> {wants|asked for} {a gift receipt|gift wrap|no plastic|plain packaging}",
        "{checked|chkd} {inventory|stock} - {ships|going out} {tues|tmrw|this week|next week|monday}",
        "{emailed|email sent to} <custo> re {delay|backorder|address|sizing}[<sep>{no reply yet|replied ok|confirmed}]",
        "<cust> {called|emailed} {re WISMO|about tracking|asking where it is}{ -|,|:} {tracking fine|in transit|out for delivery|delivered yesterday}",
        "{password reset|acct merged|duplicate acct merged|login issue fixed} {for|per} <custo>",
        "{sms|text} {opt-in|optin} {confirmed|added}",
        "{signature req|sig required|signature} {added|requested}[ per <custo>]",
        "{fragile|FRAGILE} - {double box|extra bubble|pack well}",
        "<cust> asked about {replacement parts|a replacement lid|spare parts|a refill}{,|;} {sent link|emailed link|pointed to the site}",
        "<cust> called re {lost pkg|missing pkg} - {turned up|was at neighbor's|found it}, no action",
        "{prev|previous|last} order {dmg|damaged|lost}? no - <cust> confirmed {fine|ok|all good}",
        "{wrong|old} {email|phone} on file - {updated|fixed}",
        "{tax|sales tax} {question|q} - {explained|answered}",
        "{gift card|GC} {balance|bal} {checked|confirmed} for <custo>",
        "{discount|code|promo} {didn't apply|issue} - {told|showed} <custo> {how|where} {to enter it|to apply it}{| next time}",
        "{note|card} {written|added}{: | - }{happy bday|congrats|enjoy|thank you}",
        "{packed|pack} {with care|carefully} - {fragile|glass|gift}",
    ],
})


# ---------------------------------------------------------------- English grammars: refund notes

_RULES["en"].update({
    "refund.return": [
        "3*{returned|return rec'd|rtn rec'd|back in|came back|received back}{ -|,} {restocked|inspected ok|good condition|unworn w/ tags|all good|resellable|tags on}",
        "2*{refund|refunded} {on|for} {return|the return|returned item|item sent back}[<sep>{inspected|checked|ok}]",
        "RMA <rma>[<sep>{rec'd|received|closed|processed}]",
        "<cust> {returned|sent back} {1 of 2|one item|part of the order|everything|the item}[<sep>{refunded|refund issued}]",
        "{box|package|parcel} {back|returned|received} {today|this am|yesterday}{, refund issued|. Refunded|}",
        "{inspected|checked} {and|&} {restocked|put back|ok}",
        "{return|rtn} {processed|done|complete}[<sep>{label used|own label|prepaid label}]",
        "{came back|returned} {in good shape|fine|unopened|sealed}",
        "{changed mind|didn't like it|didn't suit|wrong fit} - {refunded|returned|back to card}",
        "{refund|rfnd} {after|on} {receipt|arrival} {at|in} {wh|warehouse|returns}",
        "{rtn|return} {tracking|label} {shows|says} {delivered|rec'd}{,|;} {refunded|refund ok}",
    ],
    "refund.damaged": [
        "3*{arrived|came|showed up} {broken|damaged|cracked|<vdmg>}{ -|,|.} {refunded|refund issued|money back}[, {sent back|returned it|back in|rec'd back}]",
        "2*{dmg|damaged|broken} {in transit|on arrival|in shipping}[<sep>{photos rec'd|pics on file|photo in email}]",
        "{refund|refunded} {for|on} {dmg|damaged|broken|defective} {item|unit|piece}{|, returned|, back in}",
        "{carrier|shipping} damage{,|;| -} {claim filed|filed claim|claim open}",
        "{defect|defective|faulty|manufacturing defect}{ -|:|,} <vdmg>",
        "{photos|pics} {show|showed} {damage|<vdmg>}{,|;| -} {refunded|refund ok|approved}",
        "{quality|QC} {issue|problem}{ -|,} {refunded|refund}{| in full| line}",
        "{defective|faulty|broken} {unit|item} {returned|sent back|rec'd back}{ -|,} {refunded|refund}",
        "<vdmg>{ -|,|;} {refunded|refund}{| per photos| on return}",
    ],
    "refund.kept": [
        "3*{arrived|came|showed up} {broken|damaged|cracked|<vdmg>}{ -|,|.} {refunded|refund issued|money back}{,|;| -} {no return needed|<custn> keeping it|no need to send back|told <custo> to toss it|<custn> keeps it|not sending it back}",
        "2*{refund|refunded} {for|on} {dmg|damaged|broken|defective|faulty} {item|unit|piece}{,|;| -} {cust keeping it|no return|keep it|no need to return it}",
        "{no|not} {return|need to return|need to send back} {required|needed}{ -|,|;} {damaged|broken|<vdmg>|faulty|wrong item}",
        "{wrong|incorrect} {item|size|color|colour|flavor|scent} {sent|shipped}{,|;| -} {cust keeping it|told to keep it|no return needed|keep it, refunded|said to donate it}",
        "{refund|refunded} without {return|a return|sending back}{ -|,|:} {<vdmg>|damaged|defective|wrong item|didn't work}",
        "{allergic reaction|bad reaction|leaking|melted|expired|smelled off}{,|;| -} {refunded, no return|refunded - keep it|refunded - toss it|refund, no need to send back}",
        "<custn> {can keep|keeps|is keeping} {it|the item|the broken one}{,|;| -} {refunded|refund issued|money back}",
        "{photos|pics} {show|showed} {damage|<vdmg>}{,|;| -} {refunded, no return|refund ok, keep it|refunded, no need to send back}",
        "{not worth|too costly} {returning|shipping back}{,|;| -} {refunded|refund} {and|&} {keep it|cust keeps it}",
        "{keep|keeping} the {item|unit|product|one you have}{,|;| -} {refunded|refund issued}{| in full| per photos}",
    ],
    "refund.lost": [
        "3*{lost|missing} {in transit|in the mail|pkg|package|parcel}{ -|,|;} {refunded|refund issued|money back}",
        "2*{never arrived|never got it|didn't arrive|not received|never delivered}{ -|,|;} {refunded|refund}{| in full}",
        "{marked delivered|shows delivered} {but|though} {not received|never got it|cust never got it|nothing there}{ -|,|;} {refunded|refund}",
        "{carrier|courier} lost {it|the pkg|the package|the parcel}{,|;| -} {refunded|refund issued}[<sep>{claim filed|claim open}]",
        "{stolen|porch pirate|taken from porch}{ -|,|;} {never got it|not received}{,|;| -} {refunded|refund}",
        "{stuck|stalled} in transit {<n> days|for weeks|forever}{,|;| -} {never arrived|lost}{,|;| -} {refunded|refunding}",
        "{pkg|package|parcel} {never showed up|went missing|never turned up}{,|;| -} {refunded|refund}{| instead of reship}",
        "{lost pkg|lost package|lost parcel|LOST}{ -|:|,} {refund|refunded|money back}",
    ],
    "refund.shipping": [
        "3*{refunded|refund} {shipping|ship fee|shipping cost|postage}{| only}{| - late delivery| - delay| - slow shipping}",
        "2*{shipping|postage|ship} {refund|refunded}{ -|,|;} {arrived late|delayed|took too long|missed delivery date|upgrade didn't arrive on time}",
        "{expedited|express|2-day|overnight} {not met|didn't make it|late}{,|;| -} {refunded|refund} {shipping|the upgrade|the express fee}",
        "{free shipping|FS} {should have applied|missed|not applied}{,|;| -} {refunded|refund} {shipping|ship}",
        "{overcharged|double charged} {shipping|for shipping}{,|;| -} {refunded|fixed}",
        "{courtesy|goodwill} {shipping|ship} refund[<sep><amt>]",
        "{ship|shipping} {fee|charge} {back|refunded} {per|by} {cust request|<custo>|manager}",
    ],
    "refund.test": [
        "3*{test|testing|TEST}{| order}{ -|,|:} {refund|refunded|reversed|money back}",
        "2*{refund|refunding|reverse|reversing} {test|test order|test charge|staff test}",
        "{internal|staff|QA} test{,|;| -} {refunded|money back|reversed}",
        "{not a real order|test purchase|checkout test}{ -|,} {refunded|refund}",
    ],
    "test.order": [
        "3*{test|testing|TEST|test order|Test order}{ -|:|,} {do not ship|don't ship|do not fulfil|do not fulfill|pls ignore|ignore|please ignore|no need to ship|will cancel|not a real order}",
        "2*{testing|test of|trying} {the |our |}{new |}{checkout|theme|shipping rates|discount code|tax settings|payment setup|gift card flow|subscription app|order emails|packing slip|fulfillment app|returns app}{ - just a test, ignore| - test, do not ship| - test, not a real order| - test only}",
        "{internal|staff|team|QA} test{| order}{ -|,|:} {not a real order|no need to fulfil|ignore|cancel after|do not ship}",
        "{not a real order|fake order|dummy order}{ -|,|;} {testing|test}{| only| purposes}",
        "{placed|made} {by|from} {staff|<role>|the team|me} {to test|for testing} {checkout|the site|the new theme|shipping|the app} - {test order|ignore|do not ship}",
        "TEST{| ORDER}{ - DO NOT SHIP| DO NOT FULFILL| PLS IGNORE| ONLY}",
        "{checking|verifying} {the |}{order flow|checkout|webhook|integration|warehouse sync|label printing}{,|;| -} {test only|test order|ignore, test}",
    ],
    "test.order.qa": [
        "3*{QA|qa|Q.A.}{ -|:|,} {do not ship|don't ship|do not fulfil|do not fulfill|pls ignore|ignore|no need to ship|will cancel|not a real order}",
        "2*{checking|verifying|trying} {the |our |}{new |}{checkout|theme|shipping rates|discount code|tax settings|payment setup|gift card flow|subscription app|order emails|packing slip|fulfillment app|returns app}{ - QA only| - QA, do not ship| - not a real order| - ignore}",
        "{QA|qa} {order|check|run|pass}{ -|,|:} {not a real order|no need to fulfil|ignore|cancel after|do not ship}",
        "QA{| ORDER| CHECK}{ - DO NOT SHIP| DO NOT FULFILL| PLS IGNORE| ONLY}",
        "{QA|qa} {for|on} {the |}{new |}{app|theme|checkout|shipping profile}{,|;| -} {ignore|cancel|no need to ship}",
    ],
    "test.order.internal": [
        "3*{internal|staff|team|office}{ order| use|}{ -|:|,} {do not ship|don't ship|do not fulfil|pls ignore|ignore|no need to ship|hold}",
        "2*{placed|made} by {staff|<role>|the team|me} {to check|to try|to verify} {checkout|the site|the new theme|shipping|the app}{ - ignore| - do not ship| - not a real order|}",
        "{not a real order|internal only|staff only|team only}{ -|,|;} {do not ship|ignore|cancel}",
        "DO NOT SHIP{ - INTERNAL| - STAFF| - OFFICE|}",
        "{my own|our own|office} order{ -|,} {checking|trying} {checkout|the new rates|the discount|the app}",
    ],
    "test.order.dummy": [
        "3*{dummy|placeholder|fake} order{ -|:|,} {do not ship|ignore|pls ignore|not real}",
        "2*{checking|trying|verifying} {the |}{checkout|order flow|webhook|integration|warehouse sync|label printing|payment page}{,|;| -} {ignore|dry run|not a real order|do not ship}",
        "{dry run|trial run|checkout check|sanity check}{ -|:|,} {ignore|do not ship|no need to fulfil|cancel after}",
        "{ignore|pls ignore|please ignore} this order{| - checking checkout| - just checking| - mine}",
    ],
    "refund.test.qa": [
        "3*{QA|qa}{| order}{ -|,|:} {refund|refunded|reversed|money back}",
        "{refund|refunding|reverse|reversing} {QA|QA order|QA charge|qa check}",
        "{not a real order|checkout check}{ -|,} {refunded|refund}",
    ],
    "refund.test.internal": [
        "3*{internal|staff|team|office}{| order}{ -|,|:} {refund|refunded|reversed|money back}",
        "{refund|reverse} {staff|team|internal|own} {order|charge}",
        "{not a real order|my own order}{ -|,} {refunded|refund}",
    ],
    "refund.test.dummy": [
        "3*{dummy|fake|placeholder}{| order}{ -|,|:} {refund|refunded|reversed|money back}",
        "{refund|reverse} {checkout check|dry run|trial charge}",
        "{not a real order|just checking}{ -|,} {refunded|refund}",
    ],
    "discount.reason": [
        "3*{courtesy|goodwill|loyalty|apology|thank you} {discount|credit|pricing}",
        "2*{damaged|dented|crushed|scuffed} {box|packaging|item|lid} {credit|discount}",
        "2*{friends|friends & family|F&F|family} {discount|pricing|price}",
        "{price match|matched price|honor sale price|sale price honored}",
        "{staff|employee|team} {discount|pricing|price}",
        "{late|delayed|slow} {delivery|shipping|order} {credit|discount}",
        "{repeat|loyal|long-time|VIP} customer{| discount| pricing}",
        "{trade|bulk|stockist|volume} {pricing|discount|rate}",
        "{event|market|pop-up|show|expo} {discount|pricing|special}",
        "{creator|collab|ambassador} {discount|pricing}",
        "{manager|owner|<role>} approved{| discount| price}",
        "{phone|call-in} order {discount|deal|price}",
        "{missed|forgot} {the |}{code|promo|sale}{| - applied manually| - added by hand}",
        "{bday|birthday|anniversary} {discount|treat|gift}",
    ],
    "refund.never_shipped": [
        "3*{OOS|out of stock|sold out|no stock}{ -|,|;} {couldn't|could not|can't} {fulfil|fulfill|ship|send}{|, refunded|. Refunded}",
        "2*{item|product|variant} {discontinued|no longer available|unavailable}{,|;| -} {refunded|refunded line|refunded that item}",
        "{backorder|BO|back order} {cancelled|canceled|dropped}{ per cust| per <custo>| - cust didn't want to wait|}",
        "{never went out|didn't ship|never left}{,|;| -} {refunded|refund}",
        "{couldn't|could not} {source|restock|get} {it in time|it|more}{,|;| -} {refunded|refund issued}",
        "<cust> {didn't want to|couldn't} wait {for|on} {restock|backorder|the BO}",
        "{warehouse|wh|3PL} {short|out|miscount}{,|;| -} {refunded|refund for} the {missing|2nd|last|other} {item|unit|line}",
        "{no ETA|no restock date} from {supplier|vendor|maker}{,|;| -} {refunded|cancelled the line}",
        "{inventory|stock} {error|mismatch|miscount}{ -|:} {item|line} {not available|oversold}",
        "{oversold|overselling} - {refunded|refund} {line|item|unit}",
        "{sorry|apologies}{,|;| -} {sold out|ran out} {before|while} {we could ship|packing}",
    ],
    "refund.adjustment": [
        "3*{sale|promo|discount} {started|went live|began} {<n> days|a few days|right|the day} after {purchase|they ordered|order}{,|;| -} {refunded|refunding} {diff|difference|the difference}",
        "2*{price|sale price|promo price} {matched|honored|honoured}{|, refunded diff| - diff back to card}",
        "2*{honored|honoured|applied} {BF|black friday|sale|holiday|promo|the sale} {price|pricing|discount}{| retroactively| after the fact}",
        "{diff|difference|price difference} {refunded|back to card|returned} {per|under} {policy|our policy|price protection}",
        "PA[<sep>{sale|promo}]",
        "{code|discount|promo code} {didn't apply|failed|missed at checkout}{,|;| -} {refunded|refund} {the discount|the diff|the difference}",
        "{forgot|missed} {to use|to apply|their} {code|discount|welcome code}{,|;| -} {refunded|gave} {the |}difference",
        "{courtesy|goodwill} {discount|price match}[ - missed {the |}{sale|promo}]",
        "<cust> {saw|found} {a lower price|it cheaper|the sale price} {on|in} {our site|the newsletter|our socials|an email} - {matched|honored}",
        "{price protection|price guarantee}{| claim}{ -|:} {approved|ok}",
        "{refund|rfnd} {of|for} {sale|price} {diff|difference}",
        "{partial|part} refund{,|;| -} {price drop|sale started|marked down}",
        "{sale|promo} {diff|difference}[ <amt>]",
        "{marked down|price dropped} {after|right after} {purchase|ordering}[<sep><amt> back]",
    ],
    "refund.exchange": [
        "3*{exchanged|exch|swapped} {for|to} {a |the |}{<sz_b>|other size|different size|different color|new size}",
        "2*{size|color|colour} {swap|exchange}[<sep>{new order|see new order|new one sent}]",
        "{even|straight} {swap|exchange}[{,|;| -} {no money back|no diff}]",
        "{return|rtn} {for|toward} {exchange|a swap|new size}",
        "{credit|value} {moved|applied} to {new order|the swap|exchange order}",
        "<cust> {wanted|went with|chose} {a |the |}{<sz_b>|bigger size|smaller size|other color}{ instead|}",
        "{sent|swapped} <sz_b>{,|;| -} {got|rec'd|received} <sz_a> back",
        "{fit|size} {issue|problem} - {swapped|exchanged}",
        "<sz_a> {back|returned}{,|;| -} <sz_b> {out|sent|shipped}",
    ],
    "refund.retry": [
        "3*{re-issued|reissued|re-sent|resent|redone}{,|;| -} {1st|first|original|previous} {one|refund|attempt} {failed|errored|bounced|didn't go through}",
        "2*{refund|rfnd} {bounced|failed|errored}{,|;| -} {sent again|trying again|re-processed|reprocessed}",
        "{2nd|second} {attempt|try}{ -|:|,} {original|first} refund {errored|failed|declined}",
        "{processing error|gateway error|error} on {prev|previous|first} refund{,|;| -} {retrying|retry|re-running}",
        "{resubmitted|re-submitted|re-ran|reran} {refund|it}",
        "{refund|rfnd} {#2|2} {(first didn't go through)|- 1st failed|, first one failed}",
        "{trying|try} again[ - {card|bank} {rejected|declined} {the first|it}]",
        "{failed|declined} {refund|rfnd} {redone|fixed|re-sent}",
        "{bank|card issuer} {rejected|bounced} {it|the refund}{,|;| -} {sent|issued} again",
        "{see|re} {failed|errored} refund{ above| earlier| before}",
        "{redo|re-do}{ -|:} {last|previous} refund {never went through|errored out}",
    ],
    "refund.goodwill": [
        "3*{goodwill|good will|courtesy|gesture}[ <amt>][<sep>{sorry for the delay|for the trouble|late delivery|shipping delay|apology}]",
        "2*{sorry|apologies} {for|about} {the delay|the wait|the mixup|the hassle|the trouble}{| - partial refund| - refunded shipping}",
        "{late|delayed|slow} {delivery|shipping|dispatch}{ -|,|;} {partial refund|refunded shipping|courtesy refund}",
        "<custn> {upset|unhappy|frustrated} {re|about} {shipping time|the delay|packaging|service}{,|;| -} {refunded|gave back} {shipping|part}",
        "{make good|make-good|making good}[ <amt>]",
        "{courtesy|goodwill} {credit|refund}{| per manager| per <role>| ok'd}",
        "{for|because of} {the trouble|the inconvenience|the wait}[ - <amt>]",
        "{appeasement|appease}[ <amt>]",
    ],
    "refund.cancel": [
        "3*<custn> changed {their |}mind",
        "2*{cancelled|canceled|cxl|cancel} {per|by} {email|cust request|<custo>|phone|chat}",
        "{fraud|high risk|suspected fraud|chargeback risk}{ -|,|;} {cancelled|canceled|cxl}",
        "{duplicate|dupe|double} order{| - cxl| - cancelled| placed twice}",
        "{ordered|picked} {the |}wrong {size|color|item}{,|;| -} {will reorder|reordering|cancelled}",
        "{OOS|out of stock}{ -|,|;} {cancelled|canceled|cxl}",
        "{cancel|cancelled|canceled} before {ship|shipping|fulfillment|dispatch}",
        "{address|addr} {issue|problem|undeliverable}{ -|,|;} {cxl|cancelled}",
        "{no longer|doesn't} {needed|need it}",
        "{customer|cust} {request|asked}{| to cancel}",
        "{payment|card} {issue|problem|flagged}{ -|,|;} {cancelled|voided|cxl}",
        "{test|testing} order",
        "{found it|bought it} {elsewhere|in store|cheaper}{ -|,} {cxl|cancelled}",
    ],
    "refund.store_credit": [
        "3*{issued|refunded} {as|to} {store credit|credit|acct credit|account credit}",
        "2*{store credit|SC|credit} {per|by} {cust choice|cust request|<custo>}",
        "{credit to acct|credit on file|credited balance|credit issued}",
        "{gift card|GC|e-gift card} {issued|sent}{| for return| instead of refund}",
        "{store cr|SC|st. credit}[<sep><amt>]",
        "{credit|store credit} {instead of|not} {refund|card refund|money back}",
        "<cust> {chose|wanted|picked} {store credit|credit|a gift card}{| (bonus applied)| over refund}",
        "{returns|rtn} {credit|SC}[<sep>{RMA|ref} <rma>]",
    ],
    "refund.return_fee": [
        "3*{return|restocking|label|return label|return shipping} fee {kept|deducted|withheld|retained}[<sep><amt>]",
        "2*{minus|less|minus the|less the} {return shipping|label cost|label fee|return fee|restocking fee}[ <amt>]",
        "{fee|<amt> fee} {withheld|deducted|kept} {per policy|per our policy|as per policy|}",
        "{refund|refunded} {less|minus} <amt>{| for the label| return fee| label}",
        "{deducted|took off} {the |}{label|return label|shipping} {cost|fee}[ (<amt>)]",
        "<amt> {label|return} fee",
        "{prepaid label|our label} {used|cost deducted}",
    ],
    # rare app-style labels that name the mechanism; kept well under 3% of each kind
    "label.adjustment": ["Price adjustment", "Price match - sale price"],
    "label.retry": ["Refund retried"],
    "label.never_shipped": ["Backordered item never shipped - refunded"],
    "label.exchange": ["Exchanged through returns portal"],
    "label.cancel": ["Order canceled"],
    "label.return_fee": ["Return fee kept"],
    "label.store_credit": ["Refunded to store credit"],
})


# ---------------------------------------------------------------- Spanish

_RULES["es"].update({
    "cn": ["3*<cn_drop>", "2*<cn_gift>", "2*<cn_misc>", "2*<cn_short>"],
    "cn_short": ["5*Gracias", "3*Gracias!", "2*ninguna", "2*n/a", "Regalo", "Frágil", "Tocar el timbre", "Puerta de atrás"],
    "cn_drop": [
        "{Por favor|Favor de|Porfa|} {dejar|deje|dejarlo} {en|junto a} la {puerta trasera|puerta de atrás|puerta principal|cochera|entrada lateral|reja}[{,|.} {gracias|muchas gracias|mil gracias}]",
        "{Tocar|Toque} el timbre{| por favor|, gracias| fuerte}",
        "{Si no hay nadie|Si no estoy|Si no contestan}, {dejar|deje|dejarlo} con {el vecino|la vecina|el portero|recepción|la conserjería}",
        "{Llamar|Llame|Marcar} al llegar{| por favor|, el timbre no sirve|, el interfón no funciona}",
        "{Depto|Departamento|Apto} <unit>{,|.| -} {tocar|tocar el} {timbre|interfón}",
        "{No dejar|Por favor no dejar} en la {puerta|banqueta|entrada}{,|.} {se roban los paquetes|no es seguro}",
    ],
    "cn_gift": [
        "{Es|Es un} regalo{,|.} {no incluir|por favor sin} {el recibo|los precios|la factura}",
        "{Feliz cumpleaños|Feliz aniversario|Felicidades|Feliz Navidad|Feliz día} {<name>|mamá|abuela|amor|papá}{!|} {Con cariño|Te quiero|Besos|Abrazos}, <name>",
        "{Envolver|Envuelto} para regalo{| por favor|, gracias}",
    ],
    "cn_misc": [
        "{Gracias|Muchas gracias|Mil gracias}{!|!!|} {Me encantan sus productos|Saludos|}",
        "{Lo necesito|Necesito} {antes del|para el} {viernes|sábado|fin de semana|lunes} {si es posible|por favor|}",
        "{¿Este es|¿Es} el {color|modelo|diseño} nuevo?",
        "{¿Pueden|¿Podrían} {enviarlo|mandarlo} con mi otro pedido?",
    ],
    "cust": ["4*cliente", "2*clte", "la clienta", "el cliente", "cte"],
    "custo": ["4*cliente", "2*clte", "la clienta", "el cliente"],
    "H_free": ["sin cargo", "s/c", "gratis", "sin costo", "de cortesía", "cortesía", "no se cobra", "sin cobro", "S/C"],
    "H_rsn": ["reenvío", "reposición", "reemplazo", "nuevo envío", "reenvio", "repo"],
    "H_exch": ["cambio", "cambio de talla", "intercambio"],
    "rsv": ["reenviado", "reenviamos", "se mandó otro", "se envió otro", "mandamos otro", "enviado de nuevo"],
    "reason_any": ["perdido", "paquete perdido", "perdido por la paquetería", "llegó dañado", "llegó roto",
               "dañado en tránsito", "artículo equivocado", "falta un artículo", "robado de la entrada", "no llegó",
               "nunca llegó", "caja aplastada", "devuelto al remitente", "talla equivocada"],
    "reason_s_any": ["perdido", "dañado", "roto", "no llegó", "equivocado"],
    "replacement_new": [
        "{<H_rsn>|<H_rsn> <H_free>} {de|para|por} <ref>[<sep><reason>]",
        "<H_rsn> <ref> <H_free>",
        "<reason><sep>{se envía otro|mandamos otro|enviamos uno nuevo|sale otro} <H_free>",
        "<cust> no {recibió|recibio} {el paquete|el pedido|nada}, <rsv>[ <ref>]",
        "<H_free> <ref>",
        "{garantía|garantia} - {cambio|reemplazo} {ver|de} <ref>",
        "{marcado como pagado|pago manual} - <H_free>, <H_rsn> {de|por} <ref>",
        "{segundo|2do} envío{, el primero| - el 1ro} {se perdió|llegó roto|nunca llegó}",
        "<H_rsn> <H_free>",
    ],
    "replacement_original": [
        "<reason><sep><rsv> {en|como} <ref> <H_free>",
        "{reenviado|reemplazado|repuesto} {en|como|-} <ref>[ <H_free>]",
        "<cust> nunca {lo recibió|recibió el paquete}{,|.} {nuevo envío|reenvío} <ref>",
        "ver <ref>", "<H_rsn> <ref>", "<reason><sep><rsv> <H_free>",
    ],
    "lost_label_reship": [
        "{la etiqueta|etiqueta} nunca {fue escaneada|se escaneó|fue recogida}{,|;| -} {reenviado|nuevo pedido|se mandó otro} {en|como} <ref>",
        "sin {escaneo|movimiento} {de la paquetería|en el rastreo} {tras|después de} <n> días{,|;| -} <rsv> <ref>",
        "{la paquetería|el transportista} nunca {recogió|pasó por} el paquete{,|;| -} <H_rsn> <ref>",
        "{rastreo|guía} {sigue en|todavía en} 'etiqueta creada'{,|;| -} {reenviado|se envió otro} <ref>",
        "{la etiqueta|etiqueta} nunca {fue escaneada|se escaneó}, {reenviado|se mandó otro}",
    ],
    "phone_payment": [
        "{pedido|orden} {por teléfono|telefónico|por tel}{,|;| -} {pagado|pagó} con tarjeta",
        "{pagó|pago} por teléfono{| - aprobado| - tarjeta terminada en <last4>}",
        "{cobrado|cobro} en {terminal|la terminal}{|, aprobado|, pago completo}",
        "{llamó|llamo} para {pedir|ordenar}{,|;| -} {se cobró|cobramos} {la tarjeta|con tarjeta}",
        "{no es|NO es} {reenvío|reemplazo|cortesía}{ -|,} {pagó|pago} {completo|todo} por teléfono",
        "{llamó|llamo} por un paquete perdido{,|;| -} {compró|pidió} otro y {pagó|pago} por teléfono",
        "envío {sin cargo|gratis}, {producto|pedido} {pagado|pagó} por teléfono",
    ],
    "wholesale": [
        "{mayoreo|mayorista|cuenta mayorista} - {factura|fact.} <inv>",
        "{neto|plazo} <terms> días[<sep>{factura|OC} <po>]",
        "OC <po>[<sep>{neto <terms>|factura a enviar}]",
        "{Partner A|Partner B|Partner C} {reorden|pedido|resurtido}[<sep>{factura|fact.} <inv>]",
        "{pago|cobro} por {transferencia|cheque} {según factura|a <terms> días}",
        "{cliente|cuenta} {mayorista|de mayoreo} desde {la feria|el año pasado}{,|;} {neto <terms>|condiciones de siempre}",
        "{reorden|resurtido} - {lo mismo que la vez pasada|los más vendidos}[<sep>{OC <po>|neto <terms>}]",
        "{enviar|entregar} a {tienda|bodega|sucursal}{,|;} facturar a {oficina central|cuentas por pagar}",
        "{exento de impuestos|constancia de reventa en archivo}[<sep>{neto <terms>|OC <po>}]",
        "{primer pedido|pedido inicial} de {nueva tienda|nuevo distribuidor}[<sep>{neto <terms>|factura <inv>}]",
    ],
    "exchange_staff": [
        "{cambio|cambio de talla|cambio de color} {para|por|de} <ref>[<sep><swap>]",
        "{cambio|intercambio} sin cargo[, ver <ref>]",
        "<cust> {devuelve|regresa} <sz_a>, {enviamos|mandamos} <sz_b>[<sep><ref>]",
        "<H_exch><sep><swap>",
    ],
    "swap": ["talla <sz_a> {a|por} <sz_b>", "<sz_a> -> <sz_b>", "{otro color|color distinto}"],
    "generic": [
        "{dirección|direccion} {verificada|confirmada}[ con <custo>]",
        "{revisión de fraude|revisión antifraude} {ok|aprobada|sin problema}",
        "<cust> {llamó|preguntó} por {la talla|tallas|el tamaño}",
        "{envío dividido|envío parcial} ok {según|por} <custo>",
        "{mejorado|cambiado} a {envío express|express} - {cortesía|error nuestro}",
        "{regalo|es regalo} - sin precios en la caja",
        "{no enviar|NO enviar} antes del {lunes|viernes|día 15}",
        "{dejé|deje} mensaje de voz {sobre|por} {la dirección|el retraso}",
        "<cust> {preguntó|llamó} por un paquete perdido - {ya apareció|lo tenía el vecino}",
    ],
    "refund.return": ["{devuelto|devolución recibida}{,|;| -} {en buen estado|revisado|reingresado}", "{reembolso|reembolsado} por devolución", "<cust> {devolvió|regresó} {un artículo|todo|parte del pedido}"],
    "refund.damaged": ["{llegó|vino} {roto|dañado}{,|;| -} {reembolsado|se reembolsa}", "{dañado|roto} en {tránsito|el envío}{,|;} fotos recibidas"],
    "refund.kept": ["{llegó|vino} {roto|dañado}{,|;| -} reembolsado{,|;| -} {sin devolución|el cliente se lo queda|no hace falta devolverlo}", "{reembolso|reembolsado} sin devolución{,|;| -} {dañado|defectuoso|artículo equivocado}"],
    "refund.lost": ["{perdido|extraviado} en {tránsito|el envío}{,|;| -} reembolsado", "{nunca llegó|no llegó|no lo recibió}{,|;| -} {reembolsado|reembolso}"],
    "refund.never_shipped": ["{sin stock|agotado}{,|;| -} {no se pudo enviar|reembolsado}", "{artículo|producto} {descontinuado|no disponible}{,|;} reembolsado"],
    "refund.adjustment": ["{diferencia|dif.} de precio {reembolsada|devuelta}", "{se respetó|aplicamos} el precio de {oferta|promoción}", "{la oferta|el descuento} empezó después de la compra{,|;} se devuelve la diferencia"],
    "refund.exchange": ["{cambio|cambiado} por {otra talla|otro color|<sz_b>}", "{cambio de talla|intercambio}[{,|;} nuevo pedido]"],
    "refund.retry": ["{reenviado|reintento}{,|;| -} el primer reembolso {falló|no pasó}", "{segundo intento|nuevo intento} de reembolso"],
    "refund.goodwill": ["{cortesía|de cortesía}[ <amt>]{,|;| -} {disculpas por el retraso|por las molestias}", "{compensación|gesto comercial}[ <amt>]"],
    "refund.cancel": ["<cust> {cambió de opinión|ya no lo quiere}", "{cancelado|cancelación} {por|a pedido del} cliente", "{pedido duplicado|duplicado}{,|;| -} cancelado"],
    "refund.store_credit": ["{crédito en tienda|saldo a favor} {emitido|a pedido del cliente}", "{como|en} crédito de tienda"],
    "refund.return_fee": ["{menos|descontando} {el costo de envío|la etiqueta|la comisión}[ <amt>]", "{cargo|comisión} de devolución {retenida|descontada}[ <amt>]"],
})


# ---------------------------------------------------------------- French

_RULES["fr"].update({
    "cn": ["3*<cn_drop>", "2*<cn_gift>", "2*<cn_misc>", "2*<cn_short>"],
    "cn_short": ["5*Merci", "3*Merci !", "2*aucune", "2*rien", "Cadeau", "Fragile", "Sonner svp", "Porte arrière"],
    "cn_drop": [
        "{Merci de|Svp|Veuillez|} {laisser|déposer} {le colis |}{devant la porte|à la porte arrière|chez le voisin|à la loge|au garage|dans la boîte aux lettres}[{,|.} merci]",
        "{Sonner|Frapper}{| svp| fort|, merci}",
        "{Code|Digicode} <gate>{,|.| -} {puis|ensuite} {2e|3e|1er} étage",
        "{Si absent|En cas d'absence}, {laisser|déposer} chez {le voisin|la voisine|le gardien}",
        "{Appeler|Téléphoner} à l'arrivée{| svp|, l'interphone ne marche pas}",
    ],
    "cn_gift": [
        "{C'est un|Commande pour un} cadeau{,|.} {merci de ne pas mettre|pas de} {facture|prix}",
        "{Joyeux anniversaire|Joyeux Noël|Bonne fête|Félicitations} {<name>|maman|mamie|mon amour}{ !|} {Bisous|Je t'aime|Gros bisous}, <name>",
        "{Emballage cadeau|Papier cadeau} {svp|si possible|merci}",
    ],
    "cn_misc": [
        "{Merci|Merci beaucoup}{ !| !!|} {J'adore vos produits|Bonne journée|}",
        "{J'en ai besoin|Besoin} avant {vendredi|samedi|le week-end} {si possible|svp}",
        "{Est-ce|C'est} la nouvelle {couleur|version} ?",
    ],
    "cust": ["4*client", "2*clt", "la cliente", "le client", "cliente"],
    "custo": ["4*client", "2*clt", "la cliente", "le client"],
    "H_free": ["gratuit", "sans frais", "offert", "à titre gracieux", "geste commercial", "gratos", "zéro frais"],
    "H_rsn": ["renvoi", "remplacement", "réexpédition", "nouvel envoi", "renvoi colis"],
    "H_exch": ["échange", "échange taille", "échange couleur"],
    "rsv": ["renvoyé", "réexpédié", "on renvoie", "nouveau colis envoyé", "renvoyé ce jour"],
    "reason_any": ["colis perdu", "perdu par le transporteur", "arrivé cassé", "abîmé", "endommagé", "mauvais article",
               "article manquant", "volé", "jamais reçu", "carton écrasé", "retour à l'expéditeur", "mauvaise taille"],
    "reason_s_any": ["perdu", "cassé", "abîmé", "jamais reçu", "erreur"],
    "replacement_new": [
        "<H_rsn> <H_free> {pour|de} <ref>[<sep><reason>]",
        "{colis|cmd} <reason>{,|;| -} <rsv> <H_free>[ <ref>]",
        "<cust> n'a jamais reçu {le colis|sa commande}{,|;| -} {renvoi|nouveau colis} <ref>",
        "{geste commercial|offert} - {voir|cf} <ref>",
        "<H_rsn> <ref>", "<H_free> <H_rsn>",
        "{marqué payé|paiement manuel} - rien encaissé, <H_rsn> {pour|de} <ref>",
    ],
    "replacement_original": [
        "<reason><sep><rsv> {sur|en|via} <ref> <H_free>",
        "{remplacé|renvoyé|réexpédié} {par|sur|via} <ref>[ <H_free>]",
        "{voir|cf} <ref>", "<H_rsn> <ref>", "<reason><sep><rsv> <H_free>",
    ],
    "lost_label_reship": [
        "{étiquette|bordereau} jamais {scannée|scanné|flashé|pris en charge}{,|;| -} {renvoi|réexpédition|nouvelle commande} {sur|via} <ref>",
        "aucun {scan|mouvement} {transporteur|du transporteur} {après|depuis} <n> jours{,|;| -} <rsv> <ref>",
        "{le transporteur|le livreur} n'est jamais passé{,|;| -} <H_rsn> <ref>",
        "{étiquette|bordereau} jamais {scannée|pris en charge}, {renvoyé|nouvel envoi}",
    ],
    "phone_payment": [
        "{commande|cmd} par téléphone{,|;| -} {payé|réglé} par carte",
        "{payé|réglé} par téléphone{| - accepté| - carte se terminant par <last4>}",
        "{paiement|encaissement} {sur TPE|au terminal|par VAD}{| ok|, accepté}",
        "{a appelé|appel} pour commander{,|;| -} carte {débitée|passée}",
        "{pas un|PAS un} {renvoi|remplacement|geste commercial}{ -|,} {payé|réglé} {en entier|plein tarif} par téléphone",
        "{appel|a appelé} pour un colis perdu{,|;| -} {a commandé|en a pris} un autre, {payé|réglé} par téléphone",
    ],
    "wholesale": [
        "{revendeur|compte pro|grossiste} - {facture|fact.} <inv>",
        "{paiement|règlement} à <terms> jours[<sep>{facture|BC} <po>]",
        "{bon de commande|BC} <po>[<sep>{30 jours|facture à suivre}]",
        "{Partner A|Partner B|Partner C} {réassort|commande}[<sep>{facture|fact.} <inv>]",
        "{virement|chèque} {à réception de facture|à <terms> jours}",
        "{client pro|compte revendeur} depuis {le salon|l'an dernier}{,|;} {<terms> jours|conditions habituelles}",
        "{réassort|recommande} - {comme la dernière fois|meilleures ventes}[<sep>{BC <po>|<terms> jours}]",
        "{livrer|expédier} {à la boutique|à l'entrepôt}{,|;} {facturer|facture} au siège",
        "{exonéré de TVA|attestation revendeur reçue}[<sep>{<terms> jours|BC <po>}]",
        "{première commande|commande d'ouverture} {nouveau revendeur|nouvelle boutique}[<sep>{facture <inv>|<terms> jours}]",
    ],
    "exchange_staff": [
        "{échange|échange taille|échange couleur} {pour|de} <ref>[<sep><swap>]",
        "échange sans frais[, voir <ref>]",
        "<cust> {renvoie|retourne} <sz_a>, on envoie <sz_b>[<sep><ref>]",
        "<H_exch><sep><swap>",
    ],
    "swap": ["taille <sz_a> {en|contre} <sz_b>", "<sz_a> -> <sz_b>", "autre couleur"],
    "generic": [
        "adresse {vérifiée|confirmée}[ avec <custo>]",
        "{contrôle fraude|vérif fraude} {ok|validé|RAS}",
        "<cust> a appelé pour {la taille|les tailles|un conseil taille}",
        "{envoi en deux fois|envoi partiel} ok {pour|selon} <custo>",
        "{passé en|upgrade} express - {geste commercial|erreur de notre part}",
        "cadeau - pas de prix dans le colis",
        "{message laissé|laissé un message} {pour|concernant} {l'adresse|le retard}",
    ],
    "refund.return": ["{retour reçu|retourné}{,|;| -} {bon état|vérifié|remis en stock}", "{remboursement|remboursé} suite au retour", "<cust> a renvoyé {un article|tout|une partie}"],
    "refund.damaged": ["{arrivé|reçu} {cassé|abîmé}{,|;| -} remboursé", "{abîmé|endommagé} pendant le transport{,|;} photos reçues"],
    "refund.kept": ["{arrivé|reçu} {cassé|abîmé}{,|;| -} remboursé{,|;| -} {pas de retour|le client le garde|pas besoin de le renvoyer}", "remboursé sans retour{,|;| -} {abîmé|défectueux|mauvais article}"],
    "refund.lost": ["{perdu|égaré} pendant le transport{,|;| -} remboursé", "{jamais arrivé|jamais reçu|pas reçu}{,|;| -} {remboursé|remboursement}"],
    "refund.never_shipped": ["{rupture de stock|plus en stock}{,|;| -} {jamais expédié|remboursé}", "{article|produit} {arrêté|indisponible}{,|;} remboursé"],
    "refund.adjustment": ["différence de prix remboursée", "prix {promo|soldé} {appliqué|accordé} après coup", "{la promo|les soldes} {a commencé|ont commencé} après l'achat{,|;} différence remboursée"],
    "refund.exchange": ["échangé contre {une autre taille|une autre couleur|<sz_b>}", "{échange taille|échange}[{,|;} nouvelle commande]"],
    "refund.retry": ["{relancé|refait}{,|;| -} le premier remboursement a {échoué|été refusé}", "{2e|deuxième} tentative de remboursement"],
    "refund.goodwill": ["geste commercial[ <amt>]{,|;| -} {désolé pour le retard|pour le désagrément}", "{dédommagement|compensation}[ <amt>]"],
    "refund.cancel": ["<cust> a changé d'avis", "annulé à la demande du client", "{commande en double|doublon}{,|;| -} annulée"],
    "refund.store_credit": ["{avoir|bon d'achat} {émis|créé}", "{en avoir|avoir client} à la demande du client"],
    "refund.return_fee": ["{moins|déduction} {les frais de retour|l'étiquette}[ <amt>]", "frais de retour {retenus|déduits}[ <amt>]"],
})


# ---------------------------------------------------------------- German

_RULES["de"].update({
    "cn": ["3*<cn_drop>", "2*<cn_gift>", "2*<cn_misc>", "2*<cn_short>"],
    "cn_short": ["5*Danke", "3*Danke!", "2*keine", "2*-", "Geschenk", "Zerbrechlich", "Bitte klingeln", "Hintertür"],
    "cn_drop": [
        "{Bitte|Bitte das Paket|} {bei|beim} {Nachbarn|Nachbarin|Hausmeister} {abgeben|hinterlegen}{| falls nicht da|, danke}",
        "{Bitte|} {vor die|an der} {Hintertür|Garage|Terrasse|Haustür} {abstellen|ablegen}{|, danke| wenn niemand da ist}",
        "{Bitte|} {laut|zweimal|} klingeln{| - 3. Stock| - Hinterhaus|, danke}",
        "{Ablageort|Abstellort}: {Garage|Gartenhaus|Terrasse|Briefkasten}",
        "{Bitte|} {anrufen|kurz anrufen} {bei Ankunft|wenn Sie da sind}{| - Klingel defekt}",
    ],
    "cn_gift": [
        "{Ist ein|Das ist ein} Geschenk{,|.} {bitte keine|keine} {Rechnung|Preise} {beilegen|ins Paket}",
        "{Alles Gute zum Geburtstag|Frohe Weihnachten|Herzlichen Glückwunsch|Alles Liebe} {<name>|Mama|Oma|Schatz}{!|} {Liebe Grüße|Hab dich lieb|Kuss}, <name>",
        "{Bitte|} als Geschenk verpacken{|, danke}",
    ],
    "cn_misc": [
        "{Danke|Vielen Dank}{!|!!|} {Tolle Produkte|Liebe Grüße|}",
        "{Brauche es|Benötige es} bis {Freitag|Samstag|zum Wochenende} {wenn möglich|bitte}",
        "{Ist das|Ist es} die neue {Farbe|Version}?",
    ],
    "cust": ["4*Kunde", "2*Kd.", "Kundin", "der Kunde", "die Kundin"],
    "custo": ["4*Kunde", "2*Kd.", "Kundin"],
    "H_free": ["kostenlos", "kostenfrei", "o.B.", "ohne Berechnung", "gratis", "auf Kulanz", "Kulanz"],
    "H_rsn": ["Ersatz", "Ersatzlieferung", "Neuversand", "Nachlieferung", "Ersatzsendung"],
    "H_exch": ["Umtausch", "Tausch", "Größentausch"],
    "rsv": ["neu versendet", "erneut verschickt", "nochmal raus", "Ersatz raus", "neu verschickt"],
    "reason_any": ["Paket verloren", "verloren", "vom Versanddienstleister verloren", "beschädigt angekommen", "kaputt",
               "defekt", "falscher Artikel", "Artikel fehlt", "gestohlen", "nie angekommen", "Karton zerdrückt",
               "Retoure an Absender", "falsche Größe"],
    "reason_s_any": ["verloren", "kaputt", "defekt", "nicht angekommen", "falsch"],
    "replacement_new": [
        "<H_rsn> <H_free> {für|zu|von} <ref>[<sep><reason>]",
        "<reason><sep>{neu versendet|erneut verschickt|nochmal raus} <ref> <H_free>",
        "<cust> hat {nichts|das Paket|die Bestellung} {nie erhalten|nicht bekommen}, {Ersatz|neues Paket} <ref>",
        "{Kulanz|auf Kulanz} - {siehe|s.} <ref>",
        "<H_free> <ref>", "<H_rsn> <H_free>",
        "{als bezahlt markiert|manuell bezahlt} - nichts kassiert, <H_rsn> {für|zu} <ref>",
    ],
    "replacement_original": [
        "<reason><sep><rsv> {als|mit|unter} <ref> <H_free>",
        "{ersetzt|neu verschickt} {mit|als|durch} <ref>[ <H_free>]",
        "{siehe|s.} <ref>", "<H_rsn> <ref>", "<reason><sep><rsv> <H_free>",
    ],
    "lost_label_reship": [
        "Label nie {gescannt|abgeholt|übergeben}{,|;| -} {neu versendet|Neuversand|neue Bestellung} {als|mit} <ref>",
        "kein {Scan|Abholscan|Eingangsscan} nach <n> Tagen{,|;| -} <rsv> <ref>",
        "{Paketdienst|Fahrer} hat nie abgeholt{,|;| -} <H_rsn> <ref>",
        "Label nie gescannt, {neu versendet|Ersatz raus}",
    ],
    "phone_payment": [
        "{telefonische Bestellung|Tel.-Bestellung}{,|;| -} {per Karte bezahlt|Karte belastet}",
        "{bezahlt|Zahlung} {per Telefon|telefonisch}{| - genehmigt| - Karte endet auf <last4>}",
        "{Kartenzahlung|Zahlung} {am Terminal|über Terminal}{| ok|, genehmigt}",
        "{hat angerufen|Anruf} {zum Bestellen|für Bestellung}{,|;| -} Karte belastet",
        "{kein|KEIN} {Ersatz|Kulanzfall|Neuversand}{ -|,} {voll bezahlt|regulär bezahlt} per Telefon",
        "{Anruf|hat angerufen} wegen verlorenem Paket{,|;| -} {ein weiteres bestellt|nochmal bestellt}, {bezahlt|Karte belastet}",
    ],
    "wholesale": [
        "{Händler|B2B|Wiederverkäufer} - {Rechnung|Rg.} <inv>",
        "{Zahlungsziel|Ziel} <terms> Tage[<sep>{Rechnung|Bestellnr.} <po>]",
        "{Bestellnr.|PO} <po>[<sep>{30 Tage netto|Rechnung folgt}]",
        "{Partner A|Partner B|Partner C} {Nachbestellung|Bestellung}[<sep>{Rechnung|Rg.} <inv>]",
        "{Überweisung|Zahlung} {auf Rechnung|nach <terms> Tagen}",
        "{Händlerkunde|B2B-Kunde} seit {der Messe|letztem Jahr}{,|;} {<terms> Tage netto|übliche Konditionen}",
        "{Nachbestellung|Nachorder} - {wie letztes Mal|Bestseller}[<sep>{Bestellnr. <po>|Ziel <terms> Tage}]",
        "{Lieferung|Versand} an {Filiale|Laden|Lager}{,|;} Rechnung an {Zentrale|Buchhaltung}",
        "{steuerbefreit|Wiederverkäufer-Nachweis liegt vor}[<sep>{Ziel <terms> Tage|Bestellnr. <po>}]",
        "{Erstbestellung|Erstauftrag} {neuer Händler|neuer Laden}[<sep>{Rg. <inv>|<terms> Tage}]",
        "{Mindestmenge|MOQ} {erreicht|ok}[<sep>{Rechnung folgt|Ziel <terms> Tage}]",
    ],
    "exchange_staff": [
        "{Umtausch|Größentausch|Tausch} {für|zu} <ref>[<sep><swap>]",
        "Umtausch kostenlos[, siehe <ref>]",
        "<cust> schickt <sz_a> zurück, wir senden <sz_b>[<sep><ref>]",
        "<H_exch><sep><swap>",
    ],
    "swap": ["Größe <sz_a> {auf|gegen} <sz_b>", "<sz_a> -> <sz_b>", "andere Farbe"],
    "generic": [
        "Adresse {geprüft|bestätigt}[ mit <custo>]",
        "{Betrugsprüfung|Risikoprüfung} {ok|bestanden}",
        "<cust> hat wegen {Größe|Passform|Größenberatung} angerufen",
        "{Teillieferung|geteilte Lieferung} ok {laut|lt.} <custo>",
        "{auf Express|Express-Upgrade} - {Kulanz|unser Fehler}",
        "Geschenk - keine Preise ins Paket",
        "{Nachricht hinterlassen|AB besprochen} wegen {Adresse|Verzögerung}",
    ],
    "refund.return": ["{Retoure erhalten|zurück}{,|;| -} {einwandfrei|geprüft|eingelagert}", "Erstattung nach Retoure", "<cust> hat {einen Artikel|alles|einen Teil} zurückgeschickt"],
    "refund.damaged": ["{kaputt|beschädigt} angekommen{,|;| -} erstattet", "Transportschaden{,|;} Fotos erhalten"],
    "refund.kept": ["{kaputt|beschädigt} angekommen{,|;| -} erstattet{,|;| -} {keine Rücksendung|Kunde behält es|muss nicht zurück}", "Erstattung ohne Rücksendung{,|;| -} {beschädigt|defekt|falscher Artikel}"],
    "refund.lost": ["{Paket verloren|verloren gegangen}{,|;| -} erstattet", "{nie angekommen|nicht erhalten|nie zugestellt}{,|;| -} erstattet"],
    "refund.never_shipped": ["{nicht auf Lager|ausverkauft}{,|;| -} {nie versendet|erstattet}", "{Artikel|Produkt} {nicht mehr lieferbar|ausgelaufen}{,|;} erstattet"],
    "refund.adjustment": ["Preisdifferenz erstattet", "{Aktionspreis|Sale-Preis} nachträglich gewährt", "{Sale|Aktion} begann nach dem Kauf{,|;} Differenz erstattet"],
    "refund.exchange": ["getauscht gegen {andere Größe|andere Farbe|<sz_b>}", "{Größentausch|Umtausch}[{,|;} neue Bestellung]"],
    "refund.retry": ["{erneut ausgelöst|nochmal angestoßen}{,|;| -} erste Erstattung {fehlgeschlagen|abgelehnt}", "{2.|zweiter} Erstattungsversuch"],
    "refund.goodwill": ["Kulanz[ <amt>]{,|;| -} {sorry für die Verzögerung|wegen der Umstände}", "{Gutschrift|Entschädigung} aus Kulanz[ <amt>]"],
    "refund.cancel": ["<cust> hat es sich anders überlegt", "storniert auf Kundenwunsch", "{doppelte Bestellung|Doppelbestellung}{,|;| -} storniert"],
    "refund.store_credit": ["{Gutschein|Guthaben} {ausgestellt|erstellt}", "als {Guthaben|Gutschrift} auf Kundenwunsch"],
    "refund.return_fee": ["{abzüglich|minus} {Rücksendekosten|Retourengebühr}[ <amt>]", "Rücksendegebühr {einbehalten|abgezogen}[ <amt>]"],
})


# ---------------------------------------------------------------- tags

_TAG_VOCAB = {
    "replacement": ("replacement", "repl", "RS", "FOC", "NC", "no-charge", "comp", "cs-comp", "courtesy", "warranty",
                    "resend", "reship", "make-good", "claim", "free-replacement", "cs-replacement", "goodwill", "csr",
                    "replace", "lost-pkg", "dmg-replace"),
    "reship": ("reship", "re-ship", "resend", "RS", "label-reissue", "relabel", "lost-label", "carrier-miss",
               "wh-redo", "reshipped", "2nd-ship", "no-scan"),
    "exchange": ("exchange", "exch", "swap", "size-swap", "even-exchange", "EXCH", "xchg", "manual-exchange",
                 "staff-exchange"),
    "wholesale": ("wholesale", "WS", "B2B", "trade", "stockist", "net30", "net-terms", "retailer", "PO", "reseller"),
    "vip": ("VIP", "top-customer", "loyal", "inner-circle", "gold", "platinum", "superfan", "tier-1", "VIP-tier"),
    "gift": ("gift", "gift-order", "is-gift", "gifting", "giftwrap", "gift-note"),
    "influencer": ("influencer", "creator", "collab", "seeding", "partner-gifting", "PR", "ambassador"),
    "fraud_review": ("fraud-check-passed", "risk-reviewed", "verified", "manual-review", "risk-ok", "fraud-ok",
                     "AVS-ok", "reviewed", "hold-cleared"),
    "first_order": ("first-order", "new-customer", "1st-order", "new", "first-time"),
    "repeat": ("repeat-customer", "returning", "repeat", "2x-buyer", "returning-customer"),
    "loyalty": ("loyalty-gold", "loyalty-silver", "rewards-member", "points", "loyalty", "rewards"),
    "sms": ("sms-optin", "sms", "text-subscriber", "sms-signup"),
    "email": ("newsletter", "email-signup", "subscriber", "list", "email-optin"),
    "ugc": ("ugc-request", "review-request", "photo-review", "ugc"),
    "sale": ("bfcm", "BFCM", "black-friday", "sale", "promo", "flash-sale", "holiday-sale", "cyber"),
    "subscription": ("subscription", "subscriber", "sub", "auto-ship", "recurring", "subscribe-save"),
    "preorder": ("preorder", "pre-order"),
    "backorder": ("backorder", "BO", "awaiting-stock", "partial-ship"),
    "priority": ("priority", "rush", "expedite"),
    "cancelled": ("cancelled", "canceled", "cxl", "void"),
    "hold": ("hold", "on-hold", "address-hold", "do-not-ship"),
    "employee": ("staff", "employee", "team", "friends-family", "F&F"),
    "local": ("local", "local-delivery", "pickup", "local-pickup"),
    "international": ("intl", "international", "global"),
    "sample": ("sample", "samples-added", "free-sample"),
    "phone": ("phone-order", "phone", "call-in", "MOTO", "CS-order"),
    "imported": ("imported", "migrated", "legacy"),
    "press": ("press", "media"),
    "giveaway": ("giveaway", "contest-winner", "winner"),
    "referral": ("referral", "referred", "refer-a-friend"),
    "birthday": ("birthday", "bday-reward"),
    "review": ("review-requested", "review-left"),
    "warranty": ("warranty", "warranty-claim"),
    "return": ("returned", "return", "rma"),
}
TAG_KINDS = tuple(_TAG_VOCAB)
_TAG_NONE = {"replacement": 0.35, "reship": 0.45, "exchange": 0.5, "wholesale": 0.15, "phone": 0.55, "warranty": 0.5,
             "return": 0.5, "cancelled": 0.4, "backorder": 0.35, "imported": 0.1}
_TAG_INTERNAL = frozenset({"replacement", "reship", "exchange", "fraud_review", "hold", "phone", "cancelled",
                           "warranty", "return", "backorder", "priority"})
_NOISE_POOL = ("vip", "first_order", "repeat", "loyalty", "sms", "email", "ugc", "sale", "gift", "influencer",
               "fraud_review", "subscription", "priority", "local", "international", "sample", "press", "employee",
               "giveaway", "referral", "birthday", "review")
_TAG_STYLES = ("kebab", "title", "words", "upper", "snake", "camel", "mixed")


def _tag_key(word):
    return re.sub(r"[^a-z0-9&]", "", word.lower())


def _style_tag(word, style, prefix=""):
    tokens = [t for t in re.split(r"[-_ ]+", word) if t]
    caps = [len(t) > 1 and t.isupper() for t in tokens]
    if style == "kebab":
        s = "-".join(t.lower() for t in tokens)
    elif style == "snake":
        s = "_".join(t.lower() for t in tokens)
    elif style == "words":
        s = " ".join(t.lower() for t in tokens)
    elif style == "upper":
        s = "_".join(t.upper() for t in tokens) if len(tokens) > 1 and len(word) > 9 else "-".join(t.upper() for t in tokens)
    elif style == "title":
        s = " ".join(t if c else t[:1].upper() + t[1:] for t, c in zip(tokens, caps))
    elif style == "camel":
        s = "".join(t if c else t[:1].upper() + t[1:] for t, c in zip(tokens, caps))
    else:
        s = word
    return prefix + s


# ---------------------------------------------------------------- store voice

_COUNTRY = {
    # country: (home language, [(other language, weight)], dialect, currency style)
    "US": ("en", (("es", 0.7), ("fr", 0.15), ("de", 0.15)), "us", "usd"),
    "CA": ("en", (("fr", 0.85), ("es", 0.1), ("de", 0.05)), "us", "usd"),
    "GB": ("en", (("fr", 0.35), ("de", 0.3), ("es", 0.35)), "uk", "gbp"),
    "UK": ("en", (("fr", 0.35), ("de", 0.3), ("es", 0.35)), "uk", "gbp"),
    "IE": ("en", (("fr", 0.4), ("de", 0.3), ("es", 0.3)), "uk", "eur"),
    "AU": ("en", (("es", 0.4), ("fr", 0.3), ("de", 0.3)), "uk", "usd"),
    "NZ": ("en", (("es", 0.4), ("fr", 0.3), ("de", 0.3)), "uk", "usd"),
    "MX": ("es", (("en", 1.0),), "us", "usd"),
    "ES": ("es", (("en", 0.5), ("fr", 0.3), ("de", 0.2)), "uk", "eur"),
    "AR": ("es", (("en", 1.0),), "us", "usd"),
    "CO": ("es", (("en", 1.0),), "us", "usd"),
    "CL": ("es", (("en", 1.0),), "us", "usd"),
    "FR": ("fr", (("en", 0.6), ("es", 0.2), ("de", 0.2)), "uk", "eur"),
    "BE": ("fr", (("en", 0.4), ("de", 0.3), ("es", 0.3)), "uk", "eur"),
    "DE": ("de", (("en", 0.7), ("fr", 0.15), ("es", 0.15)), "uk", "eur"),
    "AT": ("de", (("en", 0.7), ("fr", 0.15), ("es", 0.15)), "uk", "eur"),
    "CH": ("de", (("fr", 0.5), ("en", 0.4), ("es", 0.1)), "uk", "chf"),
}
_COUNTRY_DEFAULT = ("en", (("es", 0.4), ("fr", 0.3), ("de", 0.3)), "us", "usd")

_AFFINITY = {
    "owner": {"replacement_new": 1, "replacement_original": 1, "lost_label_reship": 0.6, "phone_payment": 2,
              "wholesale": 3, "exchange_staff": 0.5, "generic": 1, "refund": 1},
    "cs": {"replacement_new": 3, "replacement_original": 3, "lost_label_reship": 1, "phone_payment": 2,
           "wholesale": 0.5, "exchange_staff": 3, "generic": 2, "refund": 3},
    "ops": {"replacement_new": 1, "replacement_original": 1, "lost_label_reship": 3, "phone_payment": 0.5,
            "wholesale": 1.5, "exchange_staff": 1, "generic": 1.5, "refund": 1},
    "warehouse": {"replacement_new": 1, "replacement_original": 1.5, "lost_label_reship": 3, "phone_payment": 0.2,
                  "wholesale": 0.5, "exchange_staff": 1, "generic": 1, "refund": 0.5},
    "va": {"replacement_new": 1.5, "replacement_original": 1.5, "lost_label_reship": 0.5, "phone_payment": 1,
           "wholesale": 0.5, "exchange_staff": 1.5, "generic": 1.5, "refund": 1.5},
}
_SKIP_BASE = {"replacement_new": 0.2, "replacement_original": 0.35, "lost_label_reship": 0.25, "phone_payment": 0.2,
              "wholesale": 0.2, "exchange_staff": 0.3, "generic": 0.04}
_REFUND_NONE = {"return": (0.66, 0.84), "damaged": (0.55, 0.7), "never_shipped": (0.56, 0.74),
                "adjustment": (0.56, 0.74), "exchange": (0.6, 0.8), "retry": (0.58, 0.78), "goodwill": (0.53, 0.68),
                "cancel": (0.6, 0.8), "store_credit": (0.6, 0.8), "return_fee": (0.58, 0.78),
                "kept": (0.55, 0.7), "lost": (0.55, 0.72), "shipping": (0.56, 0.74), "test": (0.6, 0.8)}
_REFUND_KINDS_V1 = REFUND_KINDS[:10]  # kinds whose note rates come from the voice's main stream (earlier builds)
_APP_NOTES = ("Return <rma>", "RMA <rma>", "Refund for return <rma>", "Processed by returns app - ref <rma>",
              "Returns portal ref <rma>", "[auto] return <rma> received", "Return request <rma> approved",
              "RET <rma> closed")
_APP_SUFFIX = {
    "return": ("", "", " - refunded", " (refund)"),
    "store_credit": ("", " (credit)", " - store credit", " SC"),
    "return_fee": ("", " - fee", " less fee", " (label deducted)"),
    "exchange": ("", "", " (exch)", " - swap"),
}
_ORDER_WORD = {"en": ("order", "ord"), "es": ("pedido", "ped."), "fr": ("commande", "cmd"), "de": ("Bestellung", "Best.")}
_NO_WORD = {"en": "no.", "es": "núm.", "fr": "n°", "de": "Nr."}
_REF_STYLES = ("hash", "bare", "order", "orderhash", "ordhash", "ohash", "no")


class _Staff(_Persona):
    """One member of staff: their habits stay the same in every note they write."""

    def __init__(self, r, role, home, others, bilingual, country):
        super().__init__(r.getrandbits(48), s=r.uniform(0.7, 1.5), drop=r.uniform(0.15, 0.5),
                         verb=r.uniform(0.25, 0.75), spread=0.3)
        self.role = role
        self.case = r.choices(("lower", "sentence", "asis", "lowstart", "upper"), (0.36, 0.3, 0.26, 0.06, 0.02))[0]
        self.period = r.choice((0.0, 0.0, 0.05, 0.3, 0.7, 0.95))
        self.typo = r.choice((0.0, 0.0, 0.004, 0.01, 0.02, 0.035, 0.06))
        level = r.choice((0.0, 0.15, 0.35, 0.6, 0.85))
        rng = random.Random(self.seed + 17)
        self.abbr = {lang: _abbr_table(rng, table, level) for lang, table in _ABBR.items()}
        self.ref_style = r.choices(_REF_STYLES, (0.4, 0.16, 0.14, 0.1, 0.1, 0.05, 0.05))[0]
        self.ref_alt = r.choice(_REF_STYLES)
        self.ref_mix = r.choice((0.0, 0.05, 0.15, 0.3))
        self.sep = r.choice((" - ", " - ", " - ", ", ", ", ", "; ", " / ", " -- ", " – ", ". ", " >> "))
        self.sep_mix = r.choice((0.0, 0.1, 0.25))
        self.sign = r.choice((None,) * 5 + (" -cs", " (cs)", " /ops", " - wh", " [cs]", " ~cs", " -ops", " (wh)"))
        self.p_sign = r.uniform(0.1, 0.6) if self.sign else 0.0
        langs, weights = zip(*others)
        if home == "en":
            p_other = r.choice((0.0, 0.0, 0.0, 0.004, 0.01, 0.02))
            if bilingual:
                p_other = r.uniform(0.06, 0.25) if country == "US" else r.uniform(0.15, 0.5)
            self.langs = ("en", r.choices(langs, weights)[0], 1.0 - p_other)
        else:
            self.langs = (home, r.choices(langs, weights)[0], r.uniform(0.55, 0.95))
        self.skip = {}
        for kind in STAFF_KINDS:
            base, roll = _SKIP_BASE[kind], r.random()
            if kind != "generic" and roll < 0.15:
                self.skip[kind] = 1.0  # never writes a note for this
            elif roll < 0.45:
                self.skip[kind] = min(0.9, base + r.uniform(0.1, 0.4))
            else:
                self.skip[kind] = max(0.0, base + r.uniform(-0.2, 0.05))
        self.refund_adj = r.choice((-0.1, -0.05, 0.0, 0.0, 0.05, 0.1, 0.2))
        self.level = {}
        for kind in ("replacement_new", "replacement_original"):
            prof = r.choice(((0.6, 0.3, 0.1), (0.2, 0.7, 0.1), (0.3, 0.3, 0.4), (0.45, 0.45, 0.1),
                             (0.15, 0.45, 0.4), (0.7, 0.15, 0.15)))
            self.level[kind] = [max(0.02, p + r.uniform(-0.08, 0.08)) for p in prof]

    def lang(self, r):
        home, other, p_home = self.langs
        return home if r.random() < p_home else other

    def sep_for(self, r):
        if self.sep_mix and r.random() < self.sep_mix:
            return r.choice((" - ", ", ", "; ", " / ", ". "))
        return self.sep

    def casing(self, r):
        if r.random() < 0.9:
            return self.case
        return r.choice(("lower", "sentence", "asis"))

    def ref(self, ref, lang, r):
        style = self.ref_alt if (self.ref_mix and r.random() < self.ref_mix) else self.ref_style
        placeholder = ref == REF
        num = "{num}" if placeholder else str(ref).strip().lstrip("#")
        hashed = "{name}" if placeholder else "#" + num
        word, short = _ORDER_WORD.get(lang, _ORDER_WORD["en"])
        if style == "hash":
            return hashed
        if style == "bare":
            return num
        if style == "order":
            return f"{word} {num}"
        if style == "orderhash":
            return f"{word} {hashed}"
        if style == "ordhash":
            return f"{short}{hashed}" if short == "ord" else f"{short} {hashed}"
        if style == "ohash":
            return f"o{hashed}" if lang == "en" else hashed
        return f"{_NO_WORD.get(lang, 'no.')} {num}"


class StoreVoice:
    """The free text of one store: its staff, its customers, its conventions. Build once per store."""

    def __init__(self, r: random.Random, country: str = "US", vertical: str | None = None):
        self.r = r
        self.country = (country or "US").upper()
        self.vertical = vertical
        home, others, self.dialect, self.money_style = _COUNTRY.get(self.country, _COUNTRY_DEFAULT)
        self.home = home
        seed = r.getrandbits(48)
        self.house = _Persona(seed, s=r.uniform(1.8, 2.8), drop=r.uniform(0.55, 0.8), verb=0.5, spread=0.3)
        self.crowd = _Persona(seed ^ 0x5A5A5A5A, s=r.uniform(0.3, 0.75), drop=r.uniform(0.0, 0.2),
                              verb=r.uniform(0.35, 0.6), spread=0.25, drop_weighted=False)
        self.id_styles = {k: r.randrange(len(v)) for k, v in _ID_FORMATS.items()}
        n = r.choices((2, 3, 4, 5, 6), (0.22, 0.3, 0.24, 0.15, 0.09))[0]
        roles = ["owner"] + [r.choice(("cs", "cs", "cs", "ops", "warehouse", "va")) for _ in range(n - 1)]
        p_bi = 0.3 if self.country == "US" else (0.6 if home == "en" else 0.0)
        bilingual = r.randrange(n) if r.random() < p_bi else -1
        self.staff = [_Staff(r, role, home, others, i == bilingual, self.country) for i, role in enumerate(roles)]
        self.handlers = {kind: [_AFFINITY[st.role][kind] * r.uniform(0.3, 1.6) for st in self.staff]
                         for kind in STAFF_KINDS + ("refund",)}
        # refunds: how often a note is left at all, an app's own template, a rare plain label
        self.refund_none = {k: r.uniform(*_REFUND_NONE[k]) for k in _REFUND_KINDS_V1}
        extra = random.Random(seed + 11)  # later kinds draw apart, so a store's earlier text stays the same
        self.refund_none.update({k: extra.uniform(*_REFUND_NONE[k]) for k in REFUND_KINDS if k not in self.refund_none})
        self.app = r.random() < 0.55
        self.app_template = _parse(r.choice(_APP_NOTES), "en", "app")
        self.app_share = r.uniform(0.15, 0.45)
        self.app_suffix = {k: r.choice(v) for k, v in _APP_SUFFIX.items()}
        self.refund_label = r.uniform(0.0, 0.015)
        # how often a real phone payment reads like a replacement, and a free replacement talks about calls or cards
        self.p_decoy = r.uniform(0.25, 0.42)
        self.p_callnote = r.uniform(0.06, 0.16)
        # customers
        if home == "en":
            other = r.choices(*zip(*others))[0]
            p_other = 0.02 if self.country == "US" else (0.15 if self.country == "CA" else 0.02)
            self.cust_langs = (("en", 1.0 - p_other), (other, p_other))
        else:
            self.cust_langs = ((home, 0.82), ("en", 0.18))
        self.cust_none = r.uniform(0.02, 0.06)
        self.cust_casual = r.uniform(0.05, 0.25)
        self._casual = _abbr_table(random.Random(seed + 3), _CASUAL, 1.0, p_lo=0.6)
        # tags
        self.tag_style = r.choices(_TAG_STYLES, (0.24, 0.26, 0.2, 0.07, 0.07, 0.05, 0.11))[0]
        self.tag_prefix = r.choice(("cs:", "CS - ", "ops/", "cs_", "[cs] ")) if r.random() < 0.22 else ""
        self._tag_seed = seed + 5
        self.conventions, self._tag_raw, self.tag_apply = {}, {}, {}
        used = set()
        for kind, vocab in _TAG_VOCAB.items():
            if r.random() < _TAG_NONE.get(kind, 0.2):
                self.conventions[kind] = None
                continue
            if kind == "reship" and self.conventions.get("replacement") and r.random() < 0.3:
                raw = self._tag_raw["replacement"]
            else:
                options = [w for w in vocab if _tag_key(w) not in used]
                if not options:
                    self.conventions[kind] = None
                    continue
                raw = options[min(len(options) - 1, int(r.random() ** 1.6 * len(options)))]
            self._tag_raw[kind] = raw
            self.conventions[kind] = self._styled(kind, raw, self.tag_style)
            used.add(_tag_key(raw))
            self.tag_apply[kind] = r.uniform(0.75, 0.99)
        pool = [k for k in _NOISE_POOL if self.conventions.get(k)]
        self.noise = [(k, r.uniform(0.01, 0.09) if k != "first_order" else r.uniform(0.08, 0.3))
                      for k in r.sample(pool, min(len(pool), r.randint(4, 9)))]

    # ------------------------------------------------------------ helpers

    def _styled(self, kind, raw, style):
        return _style_tag(raw, style, self.tag_prefix if kind in _TAG_INTERNAL else "")

    def _writer(self, kind, writing=False):
        weights = self.handlers[kind]
        if writing and kind in self.staff[0].skip:
            weights = [w if st.skip[kind] < 1.0 else 0.0 for w, st in zip(weights, self.staff)]
            if not any(weights):
                weights = self.handlers[kind]
        return self.r.choices(self.staff, weights)[0]

    def _money(self, x):
        r, style = self.r, self.money_style
        plain = f"{x:.2f}"
        if style == "eur":
            comma = plain.replace(".", ",")
            return r.choice((f"{comma} €", f"€{comma}", f"{comma}€", f"{plain} EUR"))
        if style == "gbp":
            return r.choice((f"£{plain}", f"£{plain}", plain))
        if style == "chf":
            return r.choice((f"CHF {plain}", f"{plain} CHF", f"Fr. {plain}"))
        return r.choice((f"${plain}", f"${plain}", plain, f"${plain}"))

    def _finish(self, st, text, lang):
        r = self.r
        text = _tidy(text)
        if not text:
            return None
        if lang == "en":
            text = _dialect(text, self.dialect, r)
        elif lang == "es":
            text = _spanish(text)
        text = _abbreviate(text, st.abbr.get(lang), r)
        text = _recase(text, st.casing(r))
        text = _ending(text, st.period, r)
        text = _typos(text, st.typo, r)
        if st.sign and r.random() < st.p_sign:
            text += st.sign
        return _unprot(text)

    # ------------------------------------------------------------ public

    def customer_note(self) -> str | None:
        """What a customer typed in the order-notes box at checkout (None: left empty)."""
        r = self.r
        if r.random() < self.cust_none:
            return None
        lang = self.cust_langs[0][0] if r.random() < self.cust_langs[0][1] else self.cust_langs[1][0]
        ctx = _Ctx(r, self.crowd, lang, voice=self)
        text = _tidy(_say(ctx, "cn"))
        if lang == "en":
            text = _dialect(text, self.dialect, r)
        elif lang == "es":
            text = _spanish(text)
        if lang == "en" and r.random() < self.cust_casual:
            text = _abbreviate(text, self._casual, r)
        roll = r.random()
        text = _recase(text, "lower" if roll < 0.26 else "lowstart" if roll < 0.3 else "upper" if roll < 0.312 else "asis")
        roll = r.random()
        rate = 0.0 if roll < 0.62 else (r.uniform(0.02, 0.06) if roll < 0.9 else r.uniform(0.08, 0.15))
        text = _unprot(_typos(text, rate, r))
        return text or None

    def staff_note(self, kind: str, ref=None, *, reason: str | None = None, require: bool = False) -> str | None:
        """A note staff left on an order. ref: the other order ('#1234', 1234, REF or None).
        reason: 'lost', 'damaged' or 'wrong' to steer replacement notes. require: never return None."""
        if kind not in STAFF_KINDS:
            raise ValueError(f"unknown staff note kind {kind!r}")
        r = self.r
        st = self._writer(kind)
        if r.random() < st.skip[kind]:
            if not require:
                return None
            st = self._writer(kind, writing=True)
        lang = st.lang(r)
        v = {"sep": st.sep_for(r), "reason": reason}
        avail = _EMPTY
        if ref is not None and ref != "":
            v["ref"] = st.ref(ref, lang, r)
            avail = frozenset(("ref",))
        rule = kind
        if kind == "phone_payment" and _has(lang, "pp_plain"):
            rule = "pp_decoy" if r.random() < self.p_decoy else "pp_plain"
        elif kind in st.level:
            level = r.choices(("explicit", "terse", "indirect"), st.level[kind])[0]
            if r.random() < self.p_callnote:
                level = "call"
            if _has(lang, f"{kind}.{level}"):
                rule = f"{kind}.{level}"
        ctx = _Ctx(r, st, lang, avail, v, house=self.house, voice=self)
        return self._finish(st, _say(ctx, rule), lang)

    def refund_note(self, kind: str, *, amount: float | None = None, require: bool = False) -> str | None:
        """The note on a refund record (usually None). amount: a fee or goodwill sum the note may quote."""
        if kind not in REFUND_KINDS:
            raise ValueError(f"unknown refund note kind {kind!r}")
        r = self.r
        st = self._writer("refund")
        p_none = min(0.9, max(0.5, self.refund_none[kind] + st.refund_adj))
        if not require and r.random() < p_none:
            return None
        if self.app and kind in _APP_SUFFIX and r.random() < self.app_share:
            ctx = _Ctx(r, _FLAT, "en", voice=self)
            out = []
            _expand(self.app_template, ctx, out)
            return _unprot("".join(out)) + self.app_suffix[kind]
        if r.random() < self.refund_label and _has("en", f"label.{kind}"):
            return r.choice(_RULES["en"][f"label.{kind}"])
        lang = st.lang(r)
        v = {"sep": st.sep_for(r)}
        avail = _EMPTY
        if amount is not None:
            v["amt"] = self._money(float(amount))
            avail = frozenset(("amt",))
        rule = f"refund.{kind}"
        words = getattr(self, "test_words", "test")
        if kind == "test" and words != "test":
            lang, rule = "en", f"refund.test.{words}"
        ctx = _Ctx(r, st, lang, avail, v, house=self.house, voice=self)
        return self._finish(st, _say(ctx, rule), lang)

    def test_note(self) -> str:
        """A note staff leave on an order they placed to try the store (never None), in the store's own words for
        such orders (test_words: "test", "qa", "internal" or "dummy"; set by the world from its surface)."""
        r = self.r
        st = self._writer("generic", writing=True)
        lang = "en"  # staff write test notes in the admin's language
        words = getattr(self, "test_words", "test")
        rule = "test.order" if words == "test" or not _has(lang, f"test.order.{words}") else f"test.order.{words}"
        ctx = _Ctx(r, st, lang, _EMPTY, {"sep": st.sep_for(r)}, house=self.house, voice=self)
        return self._finish(st, _say(ctx, rule), lang) or ("test order" if words == "test" else "internal order")

    def discount_reason(self) -> str | None:
        """What staff type as the title of a discount they add by hand on a draft or phone order."""
        r = self.r
        st = self._writer("generic", writing=True)
        lang = "en"
        ctx = _Ctx(r, st, lang, _EMPTY, {"sep": st.sep_for(r)}, house=self.house, voice=self)
        return self._finish(st, _say(ctx, "discount.reason"), lang)

    def tag(self, kind: str) -> str | None:
        """This store's tag for kind on one order: its own word, sometimes forgotten, now and then spelled another way."""
        r = self.r
        if kind not in self.conventions:
            rng = random.Random(self._tag_seed + zlib.crc32(kind.encode()))
            raw = kind.replace("_", "-")
            self._tag_raw[kind] = raw
            self.conventions[kind] = self._styled(kind, raw, self.tag_style) if rng.random() < 0.75 else None
            self.tag_apply[kind] = 0.6 + 0.35 * rng.random()
        conv = self.conventions[kind]
        if conv is None or r.random() >= self.tag_apply[kind]:
            return None
        if r.random() < 0.04:
            raw = self._tag_raw[kind]
            if r.random() < 0.5 and kind in _TAG_VOCAB:
                raw = r.choice(_TAG_VOCAB[kind])
            return self._styled(kind, raw, r.choice(_TAG_STYLES))
        return conv

    def noise_tags(self) -> list[str]:
        """Everyday tags for an ordinary order (most orders get none)."""
        out = []
        for kind, p in self.noise:
            if self.r.random() < p:
                t = self.tag(kind)
                if t and t not in out:
                    out.append(t)
        return out


# ---------------------------------------------------------------- support tickets

_MONTHS = {
    "en": ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"),
    "es": ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
           "noviembre", "diciembre"),
    "fr": ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
           "novembre", "décembre"),
}


def _ordinal(n):
    return f"{n}{'th' if 11 <= n % 100 <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def date_forms(day, lang: str = "en") -> tuple:
    """Every way a ticket may write a placed-on date (each names the month and the day)."""
    if isinstance(day, dt.datetime):
        day = day.date()
    m, d, y = day.month, day.day, day.year
    if lang == "es":
        mon = _MONTHS["es"][m - 1]
        return (f"{d} de {mon}", f"{d}/{m}", f"{d:02d}/{m:02d}/{y}", f"{d} de {mon} de {y}")
    if lang == "fr":
        mon = _MONTHS["fr"][m - 1]
        return (f"{d} {mon}", f"{d}/{m:02d}", f"{d:02d}/{m:02d}/{y}", f"{d} {mon} {y}")
    mon = _MONTHS["en"][m - 1]
    m3 = mon[:3]
    return (f"{m3} {d}", f"{mon} {d}", f"{m3} {_ordinal(d)}", f"{mon} {_ordinal(d)}", f"{m}/{d}",
            f"{m:02d}/{d:02d}", f"{m}/{d}/{y % 100:02d}", f"{m:02d}/{d:02d}/{y}", f"{d} {m3}",
            f"the {_ordinal(d)} of {mon}", f"{m3}. {d}", f"{mon} {d}, {y}")


_CUR_SIGN = {"CAD": "CA$", "AUD": "A$", "NZD": "NZ$", "MXN": "MX$"}


def amount_forms(x: float, currency: str = "USD", lang: str = "en") -> tuple:
    """Every way a ticket may write an amount."""
    cur = (currency or "USD").upper()
    plain = f"{x:.2f}"
    grouped = f"{x:,.2f}"
    comma = plain.replace(".", ",")
    if cur == "EUR":
        return (f"€{plain}", f"{comma} €", f"{comma}€", f"{plain} EUR", f"€{comma}")
    if cur == "GBP":
        return (f"£{grouped}", f"£{plain}", f"{plain} GBP")
    if cur == "USD":
        if lang == "es":
            return (f"${plain}", f"{plain} USD", f"{plain} dólares", f"${plain} USD")
        if lang == "fr":
            return (f"{comma} $", f"{plain} USD", f"{comma} $ US", f"${plain}")
        return (f"${grouped}", f"${grouped}", f"${plain}", f"{plain} USD", f"${grouped} USD", f"USD {plain}")
    if cur in _CUR_SIGN:
        return (f"{_CUR_SIGN[cur]}{plain}", f"${plain} {cur}", f"{plain} {cur}")
    return (f"{plain} {cur}", f"{cur} {plain}")


def _reason_slot(short):
    any_rule, prefix = ("reason_s_any", "rs_") if short else ("reason_any", "r_")
    names = {"lost": "lost", "damaged": "dmg", "wrong": "wrong"}

    def slot(ctx, out):
        hint = names.get(ctx.v.get("reason"))
        rule = prefix + hint if hint and _has(ctx.lang, prefix + hint) else any_rule
        _expand(_rule(ctx.lang, rule), ctx, out)

    return slot


_DYN["reason"] = _reason_slot(False)
_DYN["reason_s"] = _reason_slot(True)

_RULES["en"].update({
    "myorder.number": ["5*my order <oname>", "4*order <oname>", "2*my order (<oname>)", "2*my order number <oname>",
                       "<oname>", "my recent order <oname>", "my order no. <oname>", "order number <oname>",
                       "my last order <oname>", "the order <oname>"],
    "myorder.forgot": ["my order from <date> (the <item>)", "the order I placed on <date> for the <item>",
                       "my <item> order from <date>", "my order of the <item> on <date>",
                       "my order from <date>", "the <item> I ordered on <date>", "my order on <date> ({the|a} <item>)"],
    "myorder.charge": ["my order from <date> for <amt>", "the <amt> order I placed on <date>",
                       "my order on <date> ({<amt>|for <amt>})", "the order from <date> ({<amt>|total <amt>})"],
    "myorder.none": ["my order", "my recent order", "my last order", "the order I placed"],
    "myorder.forgot_date": ["3*my order from <date>", "2*the order I placed on <date>", "my order on <date>",
                            "the order from <date>", "what I ordered on <date>"],
    "myorder.charge_date": ["2*my order from <date>", "the order I placed on <date>", "my order on <date>"],
    "t.ident.number": ["Order <oname>.", "(order <oname>)", "Order number: <oname>", "My order number is <oname>.",
                       "It's order <oname>.", "Order no. <oname>.", "Ref: order <oname>.", "Re: <oname>",
                       "Order {#|number} is <oname>."],
    "t.ident.forgot": ["I don't have the order number, but it was the <item>, ordered {on|} <date>.",
                       "No order # handy sorry - <item>, ordered on <date>.",
                       "(I can't find the order number - it was the <item> I bought on <date>.)",
                       "It was the <item>, I ordered it {on|} <date>.",
                       "I ordered the <item> on <date> but deleted the confirmation email."],
    "t.ident.date": ["I ordered it on <date>.", "(ordered <date>)", "It was placed on <date>.",
                     "I placed it {on|around} <date>.", "Ordered {on|} <date>."],
    "t.ident.item": ["It was the <item>.", "(the <item>)", "The item was the <item>.", "I ordered the <item>."],
    "t.ident.date_charge": ["It's dated <date>.", "(dated <date>)", "The charge is from <date>.", "It posted on <date>."],
    "t.ident.amt": ["It was <amt>.", "(<amt>)", "The amount was <amt>.", "The charge was <amt>."],
    "t.ident.charge": ["It was a charge of <amt> on <date>.", "(<amt> on <date>)", "The charge is <amt> from <date>.",
                       "It's <amt>, dated <date>."],
    "t.greet": ["10*", "6*Hi,", "4*Hi", "3*Hello,", "2*Hello", "2*Hey,", "2*Hey", "Hi there,", "Hi team,",
                "Hello team,", "Good morning,", "Good afternoon,", "Hey there,", "Hi guys,", "Dear customer service,",
                "To whom it may concern,", "Hiya,", "Morning,", "Hi folks,", "Greetings,", "Hi again,",
                "Hello there,", "Hi support,"],
    "t.intro": [
        "{I'm|I am} a {long-time|regular|repeat|first-time|new} customer{,| -} {and|but} this is {a first|new for me}{.|!}",
        "{I hope|Hope} {you can help|you're well|someone can help}{.|!|}",
        "{Sorry|Apologies} to {bother|trouble} you{.|,|}",
        "{I|i} {love|really like|usually love} your {products|stuff|store}{,|.|} but{|...}",
        "{Writing|I'm writing|Reaching out} {about|regarding|re} {an order|my order|a problem}{.|:}",
        "{This|this} is {my|the} {second|2nd|third} {email|message|time asking}{.|!|}",
        "{Quick|quick} question{.|:| -}",
        "{I|i} {tried|tried calling|called} {but|and} {no one answered|got voicemail|couldn't get through}{.|,}",
    ],
    "t.emotion": [
        "{This is|It's} {really|very|so|super|pretty} {frustrating|disappointing|annoying}{.|!|!!}",
        "{I'm|I am} {a bit|really|very|kind of} {worried|upset|annoyed|confused|concerned}{.|!|}",
        "{Not happy|Not impressed|Very disappointed}{.|!|!!}",
        "{I|i} {really|} {need|needed} {this|it} for {a gift|an event|work|my trip}{.|!}",
        "{Please|Pls} help{!|!!|.}",
        "{This|this} {is|was} {the second time|not the first time} this {happened|has happened}{.|!}",
        "{I've|I have} {been a customer|ordered from you} for {years|a while|a long time}{.|!}",
        "{I|i} {know|understand} {it's|it is} a busy time{,|.} but{| still}...",
        "{Honestly|Tbh|Ugh}{,|} {kind of|really|pretty} {fed up|stressed|annoyed}{.|!|}",
    ],
    "t.close": ["{Thanks|Thank you|Thx|Many thanks} {in advance|so much|}{.|!|}",
                "{Looking forward to|Waiting for} your {reply|response|answer}{.|!|}",
                "{Have a good day|Have a nice day|Have a great day|Have a lovely day}{.|!|}",
                "{Appreciate|I appreciate} {it|your help|the help}{.|!|}",
                "{Let me know|Lmk} {if you need anything|if you need more info|what you need from me}{.|!|}"],
    "t.sign": ["5*", "4*- <fname>", "3*<fname>", "2*Thanks, <fname>", "Thank you, <fname>", "Best, <fname>",
               "Regards, <fname>", "Cheers, <fname>", "{Sent from my phone|Sent from my mobile}", "- <fname>",
               "xo <fname>", "Kind regards, <fname>", "Thanks!"],

    "t.where_is_order.issue": [
        "4*{Where is|where's|Where's} <myorder>{?|??|???}",
        "3*<myorder> {hasn't arrived|still hasn't arrived|never arrived|hasn't shown up|is not here yet|still isn't here}{ yet|}{.|!|...|}",
        "2*I {placed|made} <myorder> {over|more than|almost} {a week|two weeks|10 days|<nwk> weeks} ago and {it still hasn't arrived|I haven't received it|nothing has come|it's not here}.",
        "2*{Can you|Could you|Can u|Could someone} {check on|look into|tell me the status of|give me an update on} <myorder>{?|, please?| please}",
        "The tracking for <myorder> {hasn't updated|hasn't moved|has been stuck|still says label created|says it's in transit} {in|for} {days|a week|<nwk> weeks}{.|!|}",
        "{I'm|I am} still waiting {on|for} <myorder>{.|...| - any update?}",
        "{Is|is} <myorder> lost{?|??}[ {Tracking|The tracking} {hasn't changed|shows nothing} {in|for} {a week|days}.]",
        "I {never got|didn't get|haven't gotten} a shipping {email|confirmation|notification} for <myorder>{.| - has it shipped?|, did it ship?}",
        "{It's been|It has been} {<n> days|over a week|two weeks|ages} since I placed <myorder>{.|,} {where is it|what's going on|any news}{?|??}",
        "{Need|I need} <myorder> by {the weekend|<wday>|next week} - {is it|will it be} {on the way|shipped|coming}{?|??}",
        "{What's|Whats|What is} the status of <myorder>{?|??}",
        "{Just|just} checking on <myorder>{.|, it hasn't come yet.| - no updates since I ordered.}",
        "{Hey|hi}{,|} <myorder>{??|?| - where is it?}",
    ],
    "t.where_is_order.detail": [
        "The tracking {hasn't changed|hasn't updated|is stuck} since {<wday>|last week|the day I ordered}.",
        "{It|It's} for a {gift|birthday|trip} {so I'm|and I'm} {getting worried|a bit anxious|on a deadline}.",
        "{I|i} {checked|asked} with {my neighbors|the front desk|the mailroom|my building} and {nothing|no package}.",
        "{The|My} confirmation email said {3-5|5-7|2-4} business days.",
        "I {paid for|chose|picked} {express|expedited|faster} shipping{.|!| too.}",
        "{Your|The} site says {it shipped|fulfilled} but {there's no tracking|the tracking link doesn't work|nothing moves}.",
        "{I|i} ordered the <item>{.| if that helps.}",
    ],
    "t.where_is_order.ask": [
        "{Can you|Could you|Please} {check|look into it|find out where it is}{?|.}",
        "{Please|Pls} {let me know|advise|update me}{.|!|}",
        "{If it's lost|If it's gone}, {can you|could you|please} {send another|resend it|refund me}{?|.}",
        "{Should I|Do I need to} {wait|wait longer|file something}{?}",
        "I'd like {an update|a tracking number|to know when it'll arrive}{.|, please.}",
    ],

    "t.charged_twice.issue": [
        "4*I was charged twice for <myorder>{!|.|!!}",
        "3*{I see|There are|My bank shows|My card shows|My statement shows} {two|2} charges {for|on} <myorder>{| of <amt>| for <amt> each}{.|!|}",
        "2*{You|You guys|Your store} {double charged me|charged me twice} {for|on} <myorder>{.|!|!!}",
        "2*{Why|why} {was I|am I} charged {twice|two times} for <myorder>{?|??|?!}",
        "There's a {duplicate|double|second} charge {for|on} <myorder>{| - <amt> twice| of <amt>}.",
        "{My card|My account} {got|was} {hit|charged|debited} {twice|two times} {for|on} <myorder>[ ({<amt> each|<amt> x2|both <amt>})]{.|!}",
        "I {only|just} {placed|made} one order (<myorder>) but {got charged|was billed|see charges} {twice|two times}.",
        "{Two|2} {payments|transactions|charges} {came out|went through|are showing} for <myorder>{.|!|}",
        "{I think|I believe|Looks like} {I got double charged|I was charged twice|you charged me twice|I was double charged} {on|for} <myorder>{.|?}",
    ],
    "t.charged_twice.detail": [
        "{One|The first} {is|was} <amt> and {the other|another} {is|was} {a smaller amount|a bit less|for something else, maybe}.",
        "{Both|They} {are|were} {pending|posted|on my statement} {from|on} {the same day|the day I ordered}.",
        "{I|i} {didn't|did not} add anything after checkout{.| as far as I know.}",
        "{My|my} {bank|card company} {told me|said} to contact you first.",
        "{I|i} {have|can send} a screenshot of my statement{.| if needed.}",
        "{It|The charge} {was|is} {<amt>|the same amount} {both times|each time|twice}.",
    ],
    "t.charged_twice.ask": [
        "{Please|Pls|Can you} refund the {duplicate|extra|second} charge{.|!|?}",
        "{Can you|Could you} {check|look into this|tell me what the second charge is}{?|.}",
        "{I'd like|I want} {the extra charge|my money} {back|refunded|reversed}{.|!}",
        "{Which one|What} is the second charge for{?|??}",
        "{Please|Pls} {fix this|sort this out|advise}{.| asap.|!}",
    ],

    "t.missing_item.issue": [
        "4*<myorder> {arrived|came|was delivered} but the <item> {wasn't in the box|was missing|wasn't there|wasn't included}{.|!|}",
        "3*{The|My} <item> {is missing|was missing} from <myorder>{.|!|}",
        "2*{I only got|I received only|Only got} part of <myorder> - {the|my} <item> {was missing|isn't there|wasn't in the package}{.|!|}",
        "2*{The packing slip|The packing list|The receipt|My order confirmation} {lists|shows|says} the <item> but it {wasn't in the box|wasn't there|never came} {with|in} <myorder>.",
        "{The|My} <item> {never came|never arrived|didn't come} {with|from} <myorder>{,|.} {everything else did.|the rest arrived fine.|}",
        "{Something|An item|One item} {is|was} missing from <myorder>{:| -|,} {the|my} <item>{.|!}",
        "{Opened|I opened} <myorder> {and|but} {no|there's no|there was no} <item>{.|!|...}",
        "2*{Something|An item|One item|One of the items|One thing} {is|was} missing from <myorder>{.|!|}",
        "<myorder> {came|arrived} {but|and} {something|one thing|an item} {is|was} missing{.|!|}",
        "<myorder> {says|shows} {everything|all items} {was |were |}delivered{,|.|} but the <item> {wasn't in the box|is missing|didn't come}{.|!|}",
    ],
    "t.missing_item.detail": [
        "{The|My} box {looked|seemed} {fine|untouched|sealed|opened and retaped}.",
        "{I|i} {checked|looked through} all the {packing|paper|filler} {twice|again|carefully}.",
        "{Was|Is} it {shipped separately|on backorder|coming in another box}{?|??}",
        "{I|i} {got|received} {only one box|one package} {and|but} the email said {two|2}.",
        "{There's|There is} {no|only one} tracking number{.|!|}",
    ],
    "t.missing_item.ask": [
        "{Can you|Could you|Please} {send|ship} the <item>{?|.| asap.}",
        "{Please|Pls} {send it|send the missing item|refund the item|let me know if it's coming}{.|!|}",
        "{Is it|Is it still} coming{?|??}",
        "{I'd like|I want} {it sent|a refund for it|the item or a refund}{.|!}",
        "{What|what} {should I do|happens now}{?}",
    ],

    "t.refund_not_received.issue": [
        "4*I {returned|sent back|mailed back} {the|my} <item> from <myorder> {and|but} {haven't|have not|still haven't} {received|gotten|seen} {my|a|the} refund{.|!|}",
        "3*{Where|where} is my refund for <myorder>{?|??|?!}",
        "2*{It's|It has} been {<n> days|two weeks|over a week|<nwk> weeks} since {you received|you got|tracking shows you got} my return {for|from} <myorder>{,| and} {no refund yet|still no refund|I haven't been refunded}{.|!}",
        "2*{I'm|I am} still waiting {on|for} {the|my} refund {for|on} <myorder>[ ({<amt>|the <item>})]{.|!|}",
        "{My|The} refund {of|for} <amt> {for|on} <myorder> {hasn't shown up|isn't on my card|hasn't hit my account}{ yet|}{.|!}",
        "{You|you} {said|told me|emailed} {I'd|I would} get a refund for <myorder> {but|and} {nothing yet|it's not there|I don't see it}{.|!}",
        "{Did|did} {the|my} refund for <myorder> {go through|get processed|get sent}{?|??}[ {I|i} {returned|sent back} the <item>.]",
        "{Haven't|Have not|Still haven't} {gotten|received|seen} {my|the} refund for <myorder>{| yet| after returning the <item>}{.|!|}",
    ],
    "t.refund_not_received.detail": [
        "{The|My} return {tracking|label} {shows|says} {delivered|it was delivered to you} {on|last} {<wday>|week}.",
        "{I|i} {got|received} {an email|a confirmation} {saying|that} the refund was processed{,|.} but {nothing on my card|my bank shows nothing}.",
        "{It|The refund} was {supposed to|meant to} go back to my {card|original payment}{.|, not store credit.}",
        "{My|my} bank says {nothing is pending|there's no refund pending}.",
        "{I|i} {paid with|used} {a gift card|my debit card|a credit card}{| for part of it}.",
    ],
    "t.refund_not_received.ask": [
        "{Can you|Could you|Please} {check|look into it|confirm when it was sent}{?|.}",
        "{Please|Pls} {process|send|issue} {my|the} refund{.|!| asap.}",
        "{When|when} {will|should} I {see|get|receive} it{?|??}",
        "{I'd like|I need} {a confirmation|the refund|an update}{.|!|, please.}",
    ],

    "t.wrong_item.issue": [
        "4*{I|i} {received|got} the wrong {item|product|thing|size|color} {in|for|with} <myorder>{.|!|}",
        "3*I ordered the <item> {but|and} {got|received} {something else|a different item|the wrong size|the wrong color|someone else's order}{| in <myorder>}{.|!|}",
        "2*{The|My} <item> {in|from} <myorder> {is|was} the wrong {size|color|one|version}{.|!|}",
        "2*<myorder> {came|arrived} with the wrong {item|product|size|color}{.|!|}[ {I ordered|It should be} the <item>.]",
        "{This|That} {isn't|is not|wasn't} what I ordered{.|!|!!} {I|i} {ordered|wanted} the <item>{| (<myorder>)}.",
        "{Wrong|wrong} {item|size|color|product} {sent|shipped|received} {for|in} <myorder>{.|!|}",
        "{You|You guys} sent me {the wrong|a different|someone else's} {item|product|order|size} {for|in} <myorder>{.|!|}",
    ],
    "t.wrong_item.detail": [
        "{The|My} packing slip {says|shows} {the right item|the <item>} {though|but the item is different}.",
        "{The|the} {label|tag} {says|is} {a different size|another color|a different product}.",
        "{I|i} {haven't|have not} {opened|used|worn} it.",
        "{I|i} {need|needed} it for {a gift|an event|this weekend}{.|!|}",
        "{Photos|Pictures|Pics} {attached|available} if {needed|you need them}.",
    ],
    "t.wrong_item.ask": [
        "{Can you|Could you|Please} send the {right|correct} {one|item|size}{?|.|!}",
        "{How|how} do I {send this back|return it|swap it}{?|??}",
        "{Please|Pls} {exchange|swap|fix} it{.|!| asap.}",
        "{Do I|Should I} {keep it|send it back}{?}",
    ],

    "t.cancel_request.issue": [
        "4*{Please|Pls|Can you|Could you} cancel <myorder>{.|!|?|, thanks.}",
        "3*I {need|want|would like} to cancel <myorder>{.|!|}",
        "2*I {accidentally|mistakenly} {placed|submitted} <myorder>{| twice}{,|.} {please cancel it|can you cancel?|cancel please}",
        "2*{Is it|Is it still} {possible|too late} to cancel <myorder>{?|??}",
        "{Cancel|cancel} <myorder> {please|pls|asap|if it hasn't shipped}{.|!|}",
        "{I|i} {changed my mind|don't need it anymore|found what I needed|ordered the wrong size} - {please |}cancel <myorder>{.|!|}",
        "{I|i} {placed|submitted} <myorder> {by mistake|in error|twice by accident}{.|!} {Can|Could} you cancel {it|one of them}{?}",
        "{Please|Pls} {don't ship|stop|hold} <myorder>{,|.| -} I {need to|want to} cancel{.|!}",
    ],
    "t.cancel_request.detail": [
        "{I|i} {ordered|got} the <item> {somewhere else|in store|as a gift already}.",
        "{It|It} {hasn't|has not} shipped yet{| I think| according to the email}.",
        "{I|i} {used|entered} the wrong {address|card|size}.",
        "{My|my} {card|payment} {was|got} {charged|authorized} already.",
    ],
    "t.cancel_request.ask": [
        "{Please|Pls} {refund|confirm|let me know}{.|!| once done.}",
        "{Can you|Could you} {confirm|email me} {when it's cancelled|the cancellation}{?|.}",
        "{Thanks|Thank you} for {your help|understanding}{.|!}",
        "{I'd like|I want} a {full refund|refund to my card}{.|!}",
    ],

    "t.return_status.issue": [
        "4*{I|i} {sent back|returned|mailed back|shipped back} {the|my} <item> from <myorder> {last week|<n> days ago|a while ago|on <wday>}{.|,} {did you get it|has it arrived|did it arrive}{?|??}",
        "3*{What's|What is|Whats} the status of my return {for|on} <myorder>{?|??}",
        "2*{Has|Did} my return for <myorder> {arrive|get there|get processed}{ yet|}{?|??}",
        "2*{Checking on|Following up on|Just checking on} {the|my} return {for|of} <myorder>[ (the <item>)]{.|!|}",
        "{The|My} return {tracking|label} {for|on} <myorder> {shows|says} delivered{,|.|} {but|and} {I haven't heard anything|no update|nothing from you}{.|!}",
        "{I|i} {haven't|have not} {heard back|gotten an update|received anything} about {my|the} return {for|on} <myorder>{.|!|}",
        "{Did|did} {you|you guys} {get|receive} {my|the} <item>{ back|} {from|for} <myorder>{?|??}",
    ],
    "t.return_status.detail": [
        "{I|i} {used|printed} the {prepaid label|label from your portal|return label you sent}.",
        "{I|i} {dropped it off|mailed it} {on|last} {<wday>|week}.",
        "{I|i} {asked for|chose|wanted} {store credit|a refund to my card|an exchange}.",
        "{It|it} {was|is} {unworn|unused|unopened} {with tags|in the original box|}.",
    ],
    "t.return_status.ask": [
        "{Can you|Could you} {confirm|check|let me know}{?|.}",
        "{When|when} {will|should} I {get|see} {my refund|the credit|an update}{?|??}",
        "{Please|Pls} {update me|advise}{.|!|}",
        "{Thanks|Thank you}{!|.|}",
    ],

    "t.unknown_charge.issue": [
        "4*{I|i} {see|noticed|found} a charge {of|for} <amt> from {your store|you|your company|you guys} {and|but} {I don't recognize it|don't remember ordering|have no idea what it is}{.|!|}",
        "3*{What|what} is {this|the} <amt> charge {on <date>|from <date>|}{?|??}",
        "2*{There's|There is} a charge {on my card|on my statement|on my account} from {your store|you} {for|of} <amt>{| on <date>| dated <date>}{.|!|} {Did I order something|What is this for|I don't think I placed an order}{?|??}",
        "2*{I|i} {don't|do not} recognize {a|the} <amt> {charge|payment|transaction}[ {on|from} <date>]{.|!|}",
        "{Did|did} {someone|somebody} use my card {on|at} your {store|site}{?|??} {I see|There's} {<amt>|a charge of <amt>}[ {on|from} <date>].",
        "{Can you|Could you} {tell me|explain} what {a|the} <amt> charge {on|from} <date> {is|was} for{?|??}",
        "{I|i} {got|have} a {charge|bill|transaction} from {you|your shop} for <amt> {and|but} {I'm not sure|I can't remember} what {it's|it is} for{.|!|?}",
        "2*{I|i} got {an email|a confirmation} for <myorder> {but|and} {I didn't place it|I never ordered anything|don't remember ordering}{.|!|?} {There's|I see} a charge {too|on my card}.",
        "{Why|why} {did|do} I {get|have} a {charge|confirmation} for <myorder>{?|??} {I|i} {didn't|did not} {order|buy} anything.",
    ],
    "t.unknown_charge.detail": [
        "{I|i} {haven't|have not} {shopped with you|ordered from you} {in months|in a while|before}.",
        "{My|my} {husband|wife|partner|kid|roommate} {says|said} {they didn't|it wasn't them}.",
        "{The|the} card {is|was} {in my wallet|with me} the whole time.",
        "{I|i} {might|may} have {forgotten|ordered something} {but I don't think so|honestly not sure}.",
    ],
    "t.unknown_charge.ask": [
        "{Can you|Could you} {tell me|check} what {was ordered|it was for}{?|.}",
        "{If|if} {it's|this is} a mistake{,|} {please refund it|I want it reversed}{.|!}",
        "{Please|Pls} {explain|advise}{.|!|}",
        "{Should I|Do I need to} {cancel my card|call my bank}{?}",
    ],

    "t.item_damaged.issue": [
        "4*{The|My} <item> from <myorder> {arrived|came|showed up} {broken|damaged|cracked|<tdmg>}{.|!|!!}",
        "3*<myorder> {arrived|came|was delivered} {damaged|broken|in bad shape|crushed}{.|!|}[ {The|the} <item> {is|was} {ruined|unusable|broken|<tdmg>}.]",
        "2*{The box|The package|My package} {for|with} <myorder> was {crushed|soaked|torn open|smashed} and the <item> {is|was} {damaged|broken|<tdmg>}{.|!|}",
        "2*{Unfortunately|Sadly|Ugh,} {the|my} <item> {was|is} {damaged|broken|<tdmg>} {when it arrived|on arrival|out of the box}{| (<myorder>)}{.|!|}",
        "{I|i} {received|got} <myorder> {today|yesterday|on <wday>} and the <item> {is|was} {damaged|broken|<tdmg>}{.|!|}",
        "{The|the} <item> {I|that I} {got|received} {in|with} <myorder> {stopped working|broke|fell apart|came apart} {after|within} {a day|one use|2 days|a week}{.|!|}",
    ],
    "tdmg": ["<tdmg_v>"],
    "t.item_damaged.detail": [
        "{I|i} {took|have} {photos|pictures|pics}{.| if you need them.}",
        "{The|the} {outer box|package|mailer} {was|looked} {fine|crushed|wet|torn}.",
        "{It|it} {was|is} {a gift|for my mom|for an event}{,|.} {so this is|which is} {upsetting|stressful|bad timing}.",
        "{I|i} {haven't|have not} {used|opened} {the rest|it} yet.",
    ],
    "t.item_damaged.ask": [
        "{Can you|Could you|Please} {send a replacement|replace it|send another}{?|.|!}",
        "{I'd like|I want} {a refund|a replacement|a new one}{.|!|, please.}",
        "{Do you|Do u} need {photos|pictures|it back}{?|??}",
        "{What|what} {are my options|should I do}{?}",
    ],

    "t.change_address.issue": [
        "4*{I|i} {need|have} to {change|update|correct} the {shipping|delivery} address {on|for} <myorder>{.|!|}",
        "3*{Can|Could} {you|I} {change|update} the address {on|for} <myorder>{?|??}",
        "2*{I|i} {put|entered|typed} the wrong {address|zip code|apartment number|street number} {on|for} <myorder>{.|!|}",
        "2*{I|i} {just |recently |}moved{,|.| -} {can you|could you|please} {send|ship|redirect} <myorder> to my new address{?|.}",
        "{Please|Pls} {update|change|fix} the {address|apt number|unit number|zip} {on|for} <myorder>{.|!| before it ships.}",
        "{Is it|Is it still} possible to {change|update} where <myorder> {ships to|is going|is being sent}{?|??}",
        "{Can you|Could you} {ship|send} <myorder> to {my work|my office|my parents' house|a different address} instead{?|.}",
    ],
    "t.change_address.detail": [
        "{I|i} {updated|changed} it in my account {already|too|but the order still shows the old one}.",
        "{The|the} {apartment|unit|suite} number is missing.",
        "{I|i} {can|will} {reply with|send} the new address{.| if you need it.}",
        "{It|it} {hasn't|has not} shipped yet{,| I think,} {right|correct}{?}",
        "{The|the} zip code is {wrong|off} by one digit.",
    ],
    "t.change_address.ask": [
        "{Please|Pls} {confirm|let me know} {once|when} {it's|it is} {updated|changed}{.|!|}",
        "{Thanks|Thank you}{!|.|} {Let me know if you need anything else.|}",
        "{Can you|Could you} {confirm|check} {before it ships|asap}{?|.}",
    ],
})

_RULES["es"].update({
    "myorder.number": ["3*mi pedido <oname>", "2*el pedido <oname>", "mi orden <oname>", "la orden <oname>",
                       "mi pedido número <oname>"],
    "myorder.forgot": ["mi pedido del <date> ({el|la} <item>)", "el pedido que hice el <date> ({el|la} <item>)",
                       "mi pedido de <item> del <date>"],
    "myorder.charge": ["mi pedido del <date> por <amt>", "la compra de <amt> del <date>"],
    "myorder.none": ["mi pedido", "mi último pedido"],
    "myorder.forgot_date": ["mi pedido del <date>", "el pedido que hice el <date>"],
    "myorder.charge_date": ["mi pedido del <date>", "la compra del <date>"],
    "t.ident.number": ["Pedido <oname>.", "(pedido <oname>)", "Mi número de pedido es <oname>.", "Número de orden: <oname>"],
    "t.ident.forgot": ["No tengo el número de pedido, pero {compré|pedí} <item> el <date>.", "(sin número de pedido: <item>, pedido el <date>)"],
    "t.ident.date": ["Lo pedí el <date>.", "(pedido el <date>)"],
    "t.ident.date_charge": ["Es del <date>.", "(cargo del <date>)"],
    "t.ident.item": ["Era {el|la} <item>.", "({el|la} <item>)"],
    "t.ident.amt": ["{Fue|Era} de <amt>.", "(<amt>)"],
    "t.ident.charge": ["{Fue|Era} un cargo de <amt> el <date>.", "(<amt>, <date>)"],
    "t.greet": ["4*Hola,", "2*Hola", "Buenos días,", "Buenas tardes,", "Buen día,", "3*", "Estimados,", "Hola buenas,"],
    "t.intro": ["Les escribo por un problema con un pedido.", "{Espero que|Ojalá} me puedan ayudar.",
                "Soy cliente desde hace {años|tiempo}.", "Disculpen la molestia."],
    "t.emotion": ["{Estoy|Me siento} {muy |un poco |}{preocupada|preocupado|molesta|molesto|frustrada|frustrado}.",
                  "{Es|Esto es} {muy |}frustrante{.|!}", "{Por favor|Porfa} {ayúdenme|ayuda}{!|.}",
                  "{Lo|La} necesito {para un regalo|para el fin de semana|urgente}."],
    "t.close": ["{Gracias|Muchas gracias|Mil gracias}{!|.|}", "{Quedo|Quedo atenta|Quedo atento} a su respuesta{.|!}",
                "{Saludos|Un saludo|Atentamente}{,|.|}"],
    "t.sign": ["4*", "3*<fname>", "2*- <fname>", "Gracias, <fname>", "Saludos, <fname>"],
    "t.where_is_order.issue": ["¿{Dónde|Donde} está <myorder>{?|??}", "<myorder> {todavía no llega|no ha llegado|nunca llegó}{.|!|}",
                               "{Hice|Realicé} <myorder> hace {una semana|dos semanas|<n> días} y {no ha llegado|todavía no llega|no lo he recibido}.",
                               "El {rastreo|seguimiento} de <myorder> no se {mueve|actualiza} desde hace {días|una semana}."],
    "t.where_is_order.ask": ["¿Me pueden decir dónde está?", "¿Pueden revisarlo{| por favor}?", "Si se perdió, {¿pueden enviarlo de nuevo?|quiero un reembolso.}"],
    "t.charged_twice.issue": ["Me cobraron dos veces {por|el} <myorder>{.|!}", "Veo dos cargos {de <amt> |}por <myorder> en mi tarjeta.",
                              "{Hay|Tengo} un cargo duplicado {por|de} <myorder>{.|!}"],
    "t.charged_twice.ask": ["Por favor {reembolsen|devuelvan} el cargo duplicado.", "¿Pueden revisar el segundo cargo?"],
    "t.missing_item.issue": ["{Llegó|Recibí} <myorder> pero {falta|faltaba} {el|la} <item>{.|!}", "Falta un artículo en <myorder>{.|!}", "{El|La} <item> no venía en <myorder>{.|!}",
                             "En <myorder> no {llegó|venía} {el|la} <item>."],
    "t.missing_item.ask": ["¿Me pueden enviar {el artículo|lo que falta}?", "Quiero {que me lo envíen|un reembolso por ese artículo}."],
    "t.refund_not_received.issue": ["{Devolví|Regresé} {el|la} <item> de <myorder> y {todavía no|aún no} {recibo|me llega} el reembolso.",
                                    "¿Dónde está mi reembolso de <myorder>?",
                                    "Hace {dos semanas|<n> días} recibieron mi devolución de <myorder> y no tengo reembolso."],
    "t.refund_not_received.ask": ["¿Cuándo {lo voy a recibir|llega}?", "Por favor revisen el reembolso."],
    "t.wrong_item.issue": ["Me {llegó|enviaron} {un artículo equivocado|la talla equivocada|el color equivocado} en <myorder>.",
                           "Pedí {el|la} <item> y {me llegó otra cosa|recibí otro producto} ({en |}<myorder>)."],
    "t.wrong_item.ask": ["¿Cómo hago el cambio?", "Por favor envíen el correcto."],
    "t.cancel_request.issue": ["{Quiero|Necesito} cancelar <myorder>{.|!}", "Por favor cancelen <myorder>{.|, gracias.}",
                               "¿Todavía puedo cancelar <myorder>?"],
    "t.cancel_request.ask": ["Por favor confirmen la cancelación.", "Quiero el reembolso completo."],
    "t.return_status.issue": ["{Envié|Mandé} de vuelta {el|la} <item> de <myorder> hace {una semana|<n> días}, ¿lo recibieron?",
                              "¿Cuál es el estado de mi devolución de <myorder>?"],
    "t.return_status.ask": ["¿Me pueden confirmar?", "Gracias por avisar."],
    "t.unknown_charge.issue": ["Tengo un cargo de <amt> {del|el} <date> de su tienda y no lo reconozco.", "¿Qué es este cargo de <amt> del <date>?",
                               "Me llegó una confirmación de <myorder> pero yo no hice ningún pedido."],
    "t.unknown_charge.ask": ["¿Me pueden explicar?", "Si es un error, quiero el reembolso."],
    "t.item_damaged.issue": ["{El <item> de <myorder> {llegó|vino} {roto|dañado}|La <item> de <myorder> {llegó|vino} {rota|dañada}}{.|!}",
                             "<myorder> llegó {dañado|roto}{.|!}",
                             "<myorder> llegó dañado: {el <item> {está|venía} {roto|maltratado}|la <item> {está|venía} {rota|maltratada}}."],
    "t.item_damaged.ask": ["¿Me pueden enviar otro?", "Quiero un reembolso o un reemplazo."],
    "t.change_address.issue": ["Necesito cambiar la dirección de envío de <myorder>.", "Puse mal la dirección en <myorder>{.|, ¿la pueden corregir?}",
                               "Me mudé, ¿pueden enviar <myorder> a mi nueva dirección?"],
    "t.change_address.ask": ["Por favor confirmen el cambio.", "¿Todavía se puede?"],
})

_RULES["fr"].update({
    "myorder.number": ["3*ma commande <oname>", "2*la commande <oname>", "ma commande n° <oname>", "ma commande numéro <oname>"],
    "myorder.forgot": ["ma commande du <date> ({le|la} <item>)", "la commande passée le <date> ({le|la} <item>)",
                       "ma commande de <item> du <date>"],
    "myorder.charge": ["ma commande du <date> de <amt>", "l'achat de <amt> du <date>"],
    "myorder.none": ["ma commande", "ma dernière commande"],
    "myorder.forgot_date": ["ma commande du <date>", "la commande passée le <date>"],
    "myorder.charge_date": ["ma commande du <date>", "l'achat du <date>"],
    "t.ident.number": ["Commande <oname>.", "(commande <oname>)", "Mon numéro de commande : <oname>", "N° de commande <oname>."],
    "t.ident.forgot": ["Je n'ai pas le numéro, mais j'ai commandé {le|la} <item> le <date>.", "(pas de numéro : <item>, commandé le <date>)"],
    "t.ident.date": ["Commandé le <date>.", "(passée le <date>)"],
    "t.ident.date_charge": ["Il date du <date>.", "(prélèvement du <date>)"],
    "t.ident.item": ["C'était {le|la} <item>.", "({le|la} <item>)"],
    "t.ident.amt": ["Le montant : <amt>.", "(<amt>)"],
    "t.ident.charge": ["Un prélèvement de <amt> le <date>.", "(<amt>, <date>)"],
    "t.greet": ["4*Bonjour,", "2*Bonjour", "Bonsoir,", "3*", "Madame, Monsieur,", "Salut,"],
    "t.intro": ["Je vous écris au sujet d'une commande.", "J'espère que vous pourrez m'aider.", "Je suis cliente depuis longtemps.",
                "Désolé de vous déranger."],
    "t.emotion": ["{C'est|Franchement c'est} {très |assez |}{frustrant|décevant|agaçant}{.|!}", "Je suis {un peu |très |}{inquiète|inquiet|déçue|déçu}.",
                  "{Merci de|Svp} m'aider{!|.}", "J'en ai besoin {pour un cadeau|ce week-end|rapidement}."],
    "t.close": ["{Merci|Merci beaucoup|Merci d'avance}{!|.|}", "Dans l'attente de votre réponse{.|,}", "{Cordialement|Bien à vous|Bonne journée}{,|.|}"],
    "t.sign": ["4*", "3*<fname>", "2*- <fname>", "Merci, <fname>", "Cordialement, <fname>"],
    "t.where_is_order.issue": ["Où en est <myorder>{ ?| ??}", "<myorder> n'est {toujours pas|jamais} {arrivée|arrivé}{.|!}",
                               "J'ai passé <myorder> il y a {une semaine|deux semaines|<n> jours} et {rien reçu|toujours rien}.",
                               "Le suivi de <myorder> ne bouge plus depuis {des jours|une semaine}."],
    "t.where_is_order.ask": ["Pouvez-vous vérifier ?", "Merci de me tenir au courant.", "Si le colis est perdu, {pouvez-vous le renvoyer ?|je voudrais un remboursement.}"],
    "t.charged_twice.issue": ["J'ai été débité deux fois pour <myorder>{.|!}", "Je vois deux paiements {de <amt> |}pour <myorder> sur mon compte.",
                              "Il y a un double prélèvement pour <myorder>{.|!}"],
    "t.charged_twice.ask": ["Merci de rembourser le doublon.", "Pouvez-vous vérifier le deuxième paiement ?"],
    "t.missing_item.issue": ["J'ai reçu <myorder> mais {le|la} <item> {manquait|n'était pas dans le colis}{.|!}", "Il manque un article dans <myorder>{.|!}", "{Le|La} <item> manque dans <myorder>{.|!}"],
    "t.missing_item.ask": ["Pouvez-vous m'envoyer l'article manquant ?", "Je voudrais {l'article|un remboursement}."],
    "t.refund_not_received.issue": ["J'ai renvoyé {le|la} <item> de <myorder> et je n'ai {toujours pas|pas encore} été {remboursée|remboursé}.",
                                    "Où en est mon remboursement pour <myorder> ?",
                                    "Vous avez reçu mon retour de <myorder> il y a {deux semaines|<n> jours} et toujours pas de remboursement."],
    "t.refund_not_received.ask": ["Quand vais-je être remboursé ?", "Merci de vérifier le remboursement."],
    "t.wrong_item.issue": ["J'ai reçu {le mauvais article|la mauvaise taille|la mauvaise couleur} dans <myorder>.",
                           "J'ai commandé {le|la} <item> et j'ai reçu {autre chose|un autre produit} ({dans |}<myorder>)."],
    "t.wrong_item.ask": ["Comment faire l'échange ?", "Merci d'envoyer le bon article."],
    "t.cancel_request.issue": ["Je {voudrais|souhaite} annuler <myorder>{.|!}", "Merci d'annuler <myorder>{.|, merci.}", "Est-il encore possible d'annuler <myorder> ?"],
    "t.cancel_request.ask": ["Merci de confirmer l'annulation.", "Je voudrais un remboursement complet."],
    "t.return_status.issue": ["J'ai renvoyé {le|la} <item> de <myorder> il y a {une semaine|<n> jours}, l'avez-vous reçu ?",
                              "Où en est mon retour pour <myorder> ?"],
    "t.return_status.ask": ["Pouvez-vous confirmer ?", "Merci de me tenir au courant."],
    "t.unknown_charge.issue": ["Je vois un prélèvement de <amt> du <date> de votre boutique que je ne reconnais pas.",
                               "C'est quoi ce paiement de <amt> du <date> ?", "J'ai reçu une confirmation pour <myorder> mais je n'ai rien commandé."],
    "t.unknown_charge.ask": ["Pouvez-vous m'expliquer ?", "Si c'est une erreur, merci de rembourser."],
    "t.item_damaged.issue": ["{Le <item> de <myorder> est arrivé {cassé|abîmé}|La <item> de <myorder> est arrivée {cassée|abîmée}}{.|!}",
                             "<myorder> est arrivée {abîmée|endommagée}{.|!}",
                             "<myorder> est arrivée endommagée : {le <item> est {cassé|abîmé}|la <item> est {cassée|abîmée}}."],
    "t.item_damaged.ask": ["Pouvez-vous en renvoyer un ?", "Je voudrais un remboursement ou un remplacement."],
    "t.change_address.issue": ["Je dois changer l'adresse de livraison de <myorder>.", "Je me suis trompé d'adresse pour <myorder>{.|, pouvez-vous corriger ?}",
                               "J'ai déménagé, pouvez-vous envoyer <myorder> à ma nouvelle adresse ?"],
    "t.change_address.ask": ["Merci de confirmer le changement.", "Est-ce encore possible ?"],
})

_TICKET_MODES = {  # how often the customer gives the number / forgets it (date + item) / quotes a charge (date + amount)
    "where_is_order": (0.85, 0.15, 0.0), "charged_twice": (0.75, 0.05, 0.2), "missing_item": (0.85, 0.15, 0.0),
    "refund_not_received": (0.8, 0.15, 0.05), "wrong_item": (0.85, 0.15, 0.0), "cancel_request": (0.88, 0.12, 0.0),
    "return_status": (0.82, 0.18, 0.0), "unknown_charge": (0.3, 0.0, 0.7), "item_damaged": (0.85, 0.15, 0.0),
    "change_address": (0.9, 0.1, 0.0),
}
_TICKET_NEED = {"number": {"oname"}, "forgot": {"date", "item"}, "charge": {"date", "amt"}, "none": set()}
_TICKET_LANG = {"US": (("es", 0.04), ("fr", 0.015)), "CA": (("fr", 0.2), ("es", 0.01)), "MX": (("es", 0.85),),
                "ES": (("es", 0.85),), "FR": (("fr", 0.85),), "BE": (("fr", 0.6),)}


def _ticket_lang(r, details):
    lang = details.get("lang")
    if lang in ("en", "es", "fr"):
        return lang
    roll = r.random()
    for lang, p in _TICKET_LANG.get(str(details.get("country") or "US").upper(), (("es", 0.04), ("fr", 0.015))):
        if roll < p:
            return lang
        roll -= p
    return "en"


def _oname(name, r):
    name = str(name).strip()
    num = name.lstrip("#")
    if not num.isdigit():  # a store whose order names carry letters: customers copy the name, now and then with '#'
        return r.choices((name, f"#{num}", num), (0.6, 0.15, 0.25))[0]
    return r.choices((f"#{num}", num, f"# {num}", f"#{num}"), (0.55, 0.3, 0.03, 0.12))[0]


def ticket_text(kind: str, r: random.Random, details: dict) -> str:
    """A customer's support message about one order. details: order_name, item_title, amount, currency, placed_on,
    customer_first_name (any may be missing; optional: vertical for damage words, lang "en"/"es"/"fr" or country to
    steer the language). The text always identifies the order: its number, or (when the customer forgot it) the day it
    was placed with the item or the amount."""
    if kind not in TICKET_KINDS:
        raise ValueError(f"unknown ticket kind {kind!r}")
    details = details or {}
    lang = _ticket_lang(r, details)
    v, avail = {}, set()
    if details.get("order_name"):
        v["oname"] = _oname(details["order_name"], r)
        avail.add("oname")
    if details.get("item_title"):
        v["item"] = str(details["item_title"])
        avail.add("item")
    if details.get("amount") is not None:
        v["amt"] = r.choice(amount_forms(float(details["amount"]), details.get("currency") or "USD", lang))
        avail.add("amt")
    if details.get("placed_on"):
        v["date"] = r.choice(date_forms(details["placed_on"], lang))
        avail.add("date")
    if details.get("customer_first_name"):
        v["fname"] = str(details["customer_first_name"])
        avail.add("fname")
    if details.get("vertical"):
        v["vertical"] = details["vertical"]
    modes = ("number", "forgot", "charge")
    weights = [w if _TICKET_NEED[m] <= avail else 0.0 for m, w in zip(modes, _TICKET_MODES[kind])]
    if any(weights):
        mode = r.choices(modes, weights)[0]
    else:
        mode = next((m for m in modes if _TICKET_NEED[m] <= avail), "none")
    if mode != "number":
        avail.discard("oname")
    v["mode"] = mode
    ctx = _Ctx(r, _FLAT, lang, frozenset(avail), v)

    def say(rule):
        return _say(ctx, rule) if _has(lang, rule) else ""

    size = r.choices(("short", "medium", "long"), (0.27, 0.5, 0.23))[0]
    greet = say("t.greet") if (size != "short" or r.random() < 0.2) else ""
    body = []
    if size == "long" and r.random() < 0.55:
        body.append(say("t.intro"))
    issue = _rule(lang, f"t.{kind}.issue")
    i = _FLAT.pick(issue, r, ctx.avail) or 0
    ctx.v["issue_needs"] = _mentions(issue.alts[i])
    out = []
    _expand(issue.alts[i], ctx, out)
    body.append("".join(out))
    if (size == "medium" and r.random() < 0.35) or (size == "long" and r.random() < 0.8):
        body.append(say(f"t.{kind}.detail"))
    if size == "long" or (size == "medium" and r.random() < 0.3):
        body.append(say("t.emotion"))
    if size != "short" or r.random() < 0.3:
        body.append(say(f"t.{kind}.ask"))
    if size == "long" and r.random() < 0.6:
        body.append(say("t.close"))
    missing = _TICKET_NEED[mode] - ctx.seen
    if missing:
        frag = {frozenset({"oname"}): "number", frozenset({"date", "item"}): "forgot",
                frozenset({"date", "amt"}): "charge", frozenset({"date"}): "date", frozenset({"item"}): "item",
                frozenset({"amt"}): "amt"}[frozenset(missing)]
        if frag == "date" and mode == "charge":
            frag = "date_charge"
        piece = say(f"t.ident.{frag}")
        if r.random() < 0.5:
            body.insert(0, piece)
        else:
            body.append(piece)
    sign = say("t.sign") if (size != "short" or r.random() < 0.15) else ""
    text = _tidy(" ".join(x for x in [greet] + body + [sign] if x))
    if lang == "es":
        text = _spanish(text)
    if lang == "en" and r.random() < 0.12:
        text = _abbreviate(text, _TICKET_CASUAL, r)
    roll = r.random()
    text = _recase(text, "lower" if roll < 0.14 else "lowstart" if roll < 0.2 else "upper" if roll < 0.213 else "asis")
    roll = r.random()
    rate = 0.0 if roll < 0.55 else (r.uniform(0.01, 0.035) if roll < 0.87 else r.uniform(0.05, 0.1))
    text = _typos(text, rate, r)
    if text.endswith(".") and not text.endswith("..") and r.random() < 0.1:
        text = text[:-1]
    return _unprot(text).replace('"', "'").replace("\n", " ")


_TICKET_CASUAL = _abbr_table(random.Random(20261201), _CASUAL, 1.0, p_lo=0.6)

"""Per-store rates drawn from the real-store distributions in real_rates.json (written by fit_rates.py).

Every quantity gets its own uniform number, derived from the world seed and the quantity's name, so a store's
draws are deterministic and adding or removing one quantity never moves another.

    d = StoreDraws(seed)
    d.q("note_share")                        # empirical quantile of the real per-store distribution
    d.q("distinct_products", with_volume=True)   # drawn together with the store's order volume (copula)
    d.zi("rate_failed_refund", cap=0.2)      # a rare mechanism's rate: zero-inflated lognormal fit
    d.u("anything")                          # a plain uniform number for a design choice
"""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
from statistics import NormalDist

TABLE = json.loads((pathlib.Path(__file__).resolve().parent / "real_rates.json").read_text())
N01 = NormalDist()
Z_CLIP = 2.5  # rare-mechanism rates are drawn within +-2.5 standard deviations of the fitted lognormal


def uniform(seed: int, name: str) -> float:
    h = hashlib.sha256(f"storesim21:{seed}:{name}".encode()).digest()
    return (int.from_bytes(h[:8], "big") + 0.5) / 2.0 ** 64


def quantile(name: str, u: float) -> float:
    """The real per-store distribution's quantile at u (its 1st..99th percentiles, interpolated)."""
    e = TABLE["q"][name]
    p = e["p"]
    x = min(max(u, 0.0), 1.0) * (len(p) - 1)
    i = min(int(x), len(p) - 2)
    f = x - i
    a, b = p[i], p[i + 1]
    if e["log"] and a > 0 and b > 0:
        return math.exp(math.log(a) + f * (math.log(b) - math.log(a)))
    return a + f * (b - a)


def share_positive(name: str) -> float:
    """Share of real stores with a value above zero."""
    p = TABLE["q"][name]["p"]
    return sum(1 for v in p if v > 0) / len(p)


def zi_rate(name: str, u_zero: float, u_level: float) -> float:
    e = TABLE["zi"][name]
    if u_zero < e["p0"]:
        return 0.0
    z = max(-Z_CLIP, min(Z_CLIP, N01.inv_cdf(min(max(u_level, 1e-12), 1 - 1e-12))))
    rate = math.exp(e["mu"] + e["sigma"] * z)
    return min(rate, e["cap"]) if e.get("cap") else rate


class StoreDraws:
    def __init__(self, seed: int):
        self.seed = seed
        self.drawn = {}  # name -> value, for describe() and the calibration report

    def u(self, name: str) -> float:
        return uniform(self.seed, name)

    def coupled(self, name: str, rho: float, base: str = "orders_30d") -> float:
        """A uniform number correlated (Gaussian copula, correlation rho) with the uniform behind `base`."""
        zb = N01.inv_cdf(self.u(base))
        zo = N01.inv_cdf(self.u(name))
        return N01.cdf(rho * zb + math.sqrt(max(0.0, 1 - rho * rho)) * zo)

    def q(self, name: str, with_volume: bool = False, u: float | None = None) -> float:
        if u is None:
            u = self.coupled(name, TABLE["rho_volume"][name]) if with_volume else self.u(name)
        value = quantile(name, u)
        self.drawn[name] = value
        return value

    def zi(self, name: str, cap: float | None = None) -> float:
        value = zi_rate(name, self.u(name + ":zero"), self.u(name + ":level"))
        if cap is not None:
            value = min(value, cap)
        self.drawn[name] = value
        return value

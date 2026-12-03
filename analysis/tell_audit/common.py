"""Shared paths and loaders for the tell audit (V2.0 synthetic vs V1 synthetic vs real routine packs).

Privacy: real packs (bank_v3_routine) are read locally only. Nothing written under analysis/tell_audit/ may hold a
real row, store name, merchant id or answer-key value; real results are written as aggregates. Per-pack caches for
real packs live in the session scratchpad (CACHE), never in this folder.
"""

from __future__ import annotations

import functools
import json
import os
import pathlib
import re
import sys

import pandas as pd

QB = pathlib.Path("<repo>")
HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
RESULTS.mkdir(exist_ok=True)
CACHE = pathlib.Path(os.environ.get(
    "TELL_AUDIT_CACHE",
    "/private/tmp/claude-501/-Users-rory-documents--work-checkmate-checkmate-cm--claude-worktrees-eloquent-kalam-11acdb/"
    "d2588925-6988-445c-b01a-25525a69ff1f/scratchpad/tell_audit_cache"))
CACHE.mkdir(parents=True, exist_ok=True)
# Later builds of the V1 synthetic splits (storesim21 build 2 and build 3, Dec 3): TELL_AUDIT_BUILD=N reruns the V1
# steps on the rebuilt dev split and writes to results/buildN and a buildN cache; earlier builds' results are never
# rewritten. The V2.0 and real-pack scans do not change between builds, so later builds reuse them from build 1's cache
# and results. REFIT_MODE is the tell mode whose stems are refit to that build's own surface pools.
BUILD = os.environ.get("TELL_AUDIT_BUILD", "1")
BUILD1_CACHE, BUILD1_RESULTS = CACHE, RESULTS
REFIT_MODE = f"tells_b{BUILD}" if BUILD != "1" else None
if BUILD != "1":
    RESULTS = HERE / "results" / f"build{BUILD}"
    RESULTS.mkdir(exist_ok=True)
    CACHE = CACHE / f"build{BUILD}"
    CACHE.mkdir(parents=True, exist_ok=True)

V20_BANK = QB / "bank_v2" / "public_r4"
V1_BANK = QB / "bank_v1_synth" / "dev"
REAL_BANK = QB / "bank_v3_routine" / "tasks"
V20_SIM = QB / "storesim"
V1_SIM = QB / "storesim21"

sys.path.insert(0, str(QB / "harness"))
from grade import grade  # noqa: E402,F401

TABLES = ["orders", "line_items", "line_discount_allocations", "line_tax_lines", "discount_applications",
          "shipping_lines", "order_tax_lines", "fulfillments", "fulfillment_line_items", "refunds",
          "refund_line_items", "transactions"]
ID_COLS = {"order_id", "line_id", "refund_id", "fulfillment_id", "transaction_id", "parent_transaction_id",
           "customer_id", "product_id", "variant_id", "shipping_line_id", "name", "number", "source_name", "note",
           "tags", "code", "title", "gateway", "sku", "variant_title", "tracking_company", "tracking_ids",
           "discount_code", "discount_codes", "payment_gateways", "error_code", "line_item_group_id",
           "line_item_group_title", "selling_plan_name", "product_type", "vendor", "shipping_province_code",
           "shipping_country_code", "billing_province_code", "billing_country_code", "currency_code",
           "presentment_currency_code", "amounts_currency_code", "cancel_reason", "financial_status",
           "fulfillment_status", "return_status", "display_status", "status", "kind", "restock_type",
           "allocation_method", "target_selection", "target_type", "created_at", "processed_at", "updated_at",
           "closed_at", "cancelled_at", "in_transit_at", "delivered_at", "estimated_delivery_at"}


def v20_worlds():
    return sorted((V20_BANK / "_worlds").iterdir())


def v1_worlds():
    return sorted((V1_BANK / "_worlds").iterdir())


def seed_of(world_dir: pathlib.Path) -> int:
    return int(world_dir.name[1:])


def tasks(bank: pathlib.Path):
    out = []
    for p in sorted(bank.iterdir()):
        if not p.is_dir() or p.name.startswith("_"):
            continue
        if (p / "key" / "DROPPED").exists():
            continue
        if not (p / "question.md").exists():
            continue
        out.append(p)
    return out


def family_of(task: pathlib.Path) -> str:
    """Synthetic: the folder suffix. Real: R1..R7 from meta.json."""
    if task.parent == REAL_BANK:
        meta = json.loads((task / "key" / "meta.json").read_text())
        return str(meta.get("family", "")).split()[0]
    return task.name.split("_", 1)[1]


def real_packs():
    """(task id, pack dir, family) for the 105 held-out routine packs (DROPPED tasks left out)."""
    out = []
    for t in tasks(REAL_BANK):
        if (t / "pack" / "orders.csv").exists():
            out.append((t.name, t / "pack", family_of(t)))
    return out


def read_table(pack: pathlib.Path, name: str) -> pd.DataFrame | None:
    f = pack / f"{name}.csv"
    if not f.exists():
        return None
    head = pd.read_csv(f, nrows=0)
    dtypes = {c: str for c in head.columns if c in ID_COLS}
    df = pd.read_csv(f, dtype=dtypes, keep_default_na=False, na_values=[""], low_memory=False)
    for c in df.columns:
        if c in dtypes:
            df[c] = df[c].where(df[c].notna(), None)
    return df


@functools.lru_cache(maxsize=4)
def load_pack(pack: str) -> dict:
    pack = pathlib.Path(pack)
    out = {}
    for name in TABLES:
        df = read_table(pack, name)
        if df is not None:
            out[name] = df
    return out


def utc(series) -> pd.Series:
    return pd.to_datetime(series, utc=True, errors="coerce", format="mixed")


def bool_col(series) -> pd.Series:
    return series.astype(str).str.lower().isin(["true", "1", "t", "yes"])


def text(series) -> pd.Series:
    return series.fillna("").astype(str)


ORDER_REF = re.compile(r"#\s?(\d{3,9})\b")

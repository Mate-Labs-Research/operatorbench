"""Store keys: s001, s002, ... = a store's 1-based position in _stores_in_list.sqlfrag (sorted by merchant id).

Outputs in this folder carry the key in their merchant_id column instead of the merchant id, so no file other than the
store-list fragment holds a merchant id. Sorting by key is the same as sorting by merchant id.
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def store_ids() -> list:
    """Merchant ids of this run's stores, in list order (only ever held in memory)."""
    return [x.strip().strip("'") for x in (HERE / '_stores_in_list.sqlfrag').read_text().strip().strip('()').split(',')]


def key_map() -> dict:
    """merchant id -> store key."""
    return {m: f's{i:03d}' for i, m in enumerate(store_ids(), 1)}


def id_map() -> dict:
    """store key -> merchant id."""
    return {k: m for m, k in key_map().items()}

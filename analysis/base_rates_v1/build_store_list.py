"""Write this run's store list: the first run's list (../base_rates/_stores_in_list.sqlfrag) without the held-out stores
(../base_rates/heldout_merchants.txt), sorted by merchant id, as a SQL IN-list in _stores_in_list.sqlfrag.

_stores_in_list.sqlfrag is the only file in this folder that holds merchant ids. Every other file refers to a store by its
store key: s001, s002, ... = its 1-based position in this list (see store_keys.py).
Run: venv/bin/python build_store_list.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
FIRST = HERE.parent / 'base_rates'

first = [x.strip().strip("'") for x in (FIRST / '_stores_in_list.sqlfrag').read_text().strip().strip('()').split(',')]
held = {x.strip() for x in (FIRST / 'heldout_merchants.txt').read_text().split() if x.strip()}
assert len(first) == len(set(first)) and held <= set(first), 'every held-out store should be in the first-run list once'
kept = sorted(set(first) - held)
(HERE / '_stores_in_list.sqlfrag').write_text('(' + ','.join(f"'{m}'" for m in kept) + ')')
print(f'first run: {len(first)} stores; held out: {len(held)}; this run: {len(kept)}')

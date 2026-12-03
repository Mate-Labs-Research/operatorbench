"""Check that no file in this folder except _stores_in_list.sqlfrag holds a merchant id, a store name, an email address
or an order name. Prints findings to the console only (exit code 1 if any).

    venv/bin/python privacy_check.py
"""
import pathlib
import re
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_sql import EMAIL_RE, ORDER_NAME_COL, generic, store_name_patterns  # noqa: E402

stores = pd.read_csv(HERE.parent.parent / 'stores.csv', keep_default_na=False)
ids = set(stores.merchant_id)
ID_LIKE = re.compile(r'(?<![0-9a-z])0[0-9a-hjkmnp-tv-z]{25}(?![0-9a-z])')
PHONE = re.compile(r'\(\d{3}\)\s?\d{3}-\d{4}|\b\d{3}[-.]\d{3}[-.]\d{4}\b')
pats = store_name_patterns()
problems, generic_hits = [], {}

for f in sorted(HERE.iterdir()):
    if f.is_dir() or f.name == '_stores_in_list.sqlfrag' or f.suffix == '.pyc':
        continue
    text = f.read_text(errors='ignore')
    low = text.lower().replace('your-gcp-project', '')  # the warehouse project id, not a merchant's store
    for m in set(ID_LIKE.findall(low)):
        problems.append(f'{f.name}: merchant id' if m in ids else f'{f.name}: id-like token')
    if EMAIL_RE.search(text):
        problems.append(f'{f.name}: email address')
    if PHONE.search(text):
        problems.append(f'{f.name}: phone-like number')
    for v, p in pats:
        if p.search(low) or p.search(f.name.lower()):
            if generic(v):
                generic_hits.setdefault(f.name, set()).add(v)
            else:
                problems.append(f'{f.name}: store name')
    if f.suffix == '.csv' and f.with_suffix('.sql').name in ORDER_NAME_COL and f.stat().st_size:
        names = pd.read_csv(f, keep_default_na=False)['name']
        if not names.str.fullmatch(r'o\d{3}').all():
            problems.append(f'{f.name}: order names')

for k, v in sorted(generic_hits.items()):  # ordinary words that are also a store's name: listed for a reader to confirm
    print(f'ordinary-word match (not masked): {k}: {len(v)} word(s)')
print('\n'.join(sorted(set(problems))) or 'no merchant id, store name, email, phone number or order name found')
sys.exit(1 if problems else 0)

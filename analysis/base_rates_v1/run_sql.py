"""Run one of this folder's .sql files through bin/bq.sh and write its .csv output beside it.

    venv/bin/python run_sql.py <file.sql> [cap_gb] [max_rows]

The saved .sql files hold placeholders instead of merchant ids, which are filled in only in the query text sent to
BigQuery (piped to bq.sh on stdin, never written to disk):
  __STORES__          this run's store list (_stores_in_list.sqlfrag)
  __M12_SAMPLE__      the mechanism 12 sample (m12_sample_stores.csv), as an IN-list
  __M12_FIRST__       the first store of that sample (by store key), as an IN-list
  __STORE_sNNN__      one store, by store key (single-store validation runs)
Every query is sent with a first line "-- base_rates_v1/<file>" so cost_log.sql can find it.

Before the output is written: merchant ids are replaced by store keys (an id outside this run's list stops the run),
emails and store names in text cells are masked ("[email]", "[store]"), and in per-order validation listings the order
name is replaced by a running label (o001, o002, ... in the query's own order).
"""
import csv
import io
import pathlib
import re
import subprocess
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
QB = HERE.parent.parent
BQ = QB / 'bin' / 'bq.sh'
sys.path.insert(0, str(HERE))
from store_keys import id_map, key_map  # noqa: E402

# per-order validation listings: column holding the order name
ORDER_NAME_COL = {'v02_lapsed_auth_1store.sql': 'name', 'v05_lapsed_paid_1store.sql': 'name',
                  'v06_failed_refunds_1store.sql': 'name', 'vA_txn_flags_list_1store.sql': 'name',
                  'vA_txn_flags_list_store2.sql': 'name', 'vB_reuse_list_store3.sql': 'name'}
DEFAULT_CAP = {'qE_summary_column_sample.sql': 50, 'vE_summary_column_1store.sql': 50}

ID_RE = re.compile(r'\b01[0-9a-z]{24}\b')
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
NUMERIC_RE = re.compile(r'^(-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?|true|false|)$')
# A one-word name that is an ordinary English word (the system word list) or a number hits generic text ("level",
# "purple"), so such a match is only reported, not masked; multi-word names and coined words are masked.
DICT_WORDS = {w.strip().lower() for w in open('/usr/share/dict/words')}


def generic(variant: str) -> bool:
    return ' ' not in variant and (variant.isdigit() or variant in DICT_WORDS)
# generic last words of store names and handles ("<brand> Sandbox", "<brand>-dev", "<brand> Beauty"): the brand alone is
# also matched
GENERIC_TAIL = {'sandbox', 'staging', 'dev', 'test', 'shop', 'store', 'official', 'inc', 'co', 'llc', 'ltd', 'us', 'usa', 'uk',
                'ca', 'canada', 'eu', 'au', 'intl', 'international', 'global', 'brand', 'brands', 'company', 'beauty',
                'skincare', 'skin', 'home', 'hair', 'footwear', 'products', 'shoes', 'cbd', 'box', 'jeans', 'supplements',
                'goods', 'labs', 'health', 'boutique', 'collection', 'botanicals', 'society', 'nyc', 'designs', 'organics',
                'apparel', 'clothing', 'wellness', 'cosmetics', 'studio', 'collective', 'group', 'wholesale', 'outlet'}
# corporate-gifting client accounts used as gateway names ("<COMPANY>-<7-character code>"): a store's customers
CLIENT_RE = re.compile(r'(?<![A-Za-z0-9])[A-Z][A-Z0-9]{2,}-[A-Z0-9]{7}(?![A-Za-z0-9])')


def store_name_patterns():
    st = pd.read_csv(QB / 'stores.csv', keep_default_na=False, usecols=['name', 'shopify_url'])
    variants = set()
    for name, url in zip(st['name'], st['shopify_url']):
        n = name.strip().lower()
        variants.add(n)
        squashed = re.sub(r'[^a-z0-9]', '', n)
        if len(squashed) >= 6:
            variants.add(squashed)
        handle = url.split('.myshopify.com')[0].lower()
        variants.add(handle)
        for toks in (re.findall(r'[a-z0-9]+', n), handle.split('-')):
            toks = [t for t in toks if t != 'the']
            while len(toks) > 1 and toks[-1] in GENERIC_TAIL:
                toks = toks[:-1]
            variants.add(' '.join(toks))
    variants = {v for v in variants if len(v) >= 4}
    return [(v, re.compile(r'(?<![a-z0-9])' + r'[\s_-]+'.join(re.escape(w) for w in v.split(' ')) + r'(?![a-z0-9])', re.I))
            for v in sorted(variants, key=len, reverse=True)]


def fill(sql: str) -> str:
    keys = id_map()
    sql = sql.replace('__STORES__', (HERE / '_stores_in_list.sqlfrag').read_text().strip())
    if '__M12_SAMPLE__' in sql or '__M12_FIRST__' in sql:
        sample = sorted(pd.read_csv(HERE / 'm12_sample_stores.csv').merchant_id)
        sql = sql.replace('__M12_SAMPLE__', '(' + ','.join(f"'{keys[k]}'" for k in sample) + ')')
        sql = sql.replace('__M12_FIRST__', f"('{keys[sample[0]]}')")
    sql = re.sub(r'__STORE_(s[0-9]{3})__', lambda m: keys[m.group(1)], sql)
    left = re.findall(r'__[A-Za-z0-9_]+__', sql)
    assert not left, f'unfilled placeholder(s): {left}'
    return sql


def scrub(text: str, order_col: str | None, report: dict) -> str:
    keys = key_map()
    rows = list(csv.reader(io.StringIO(text)))
    header = rows[0]
    oc = header.index(order_col) if order_col else None
    labels, clients = {}, {}
    pats = store_name_patterns()

    def client(m):
        return clients.setdefault(m.group(0), f'CLIENT{len(clients) + 1:02d}-XXXXXXX')

    for r in rows[1:]:
        client_row = None
        for j, cell in enumerate(r):
            def to_key(m):
                if m.group(0) not in keys:
                    raise SystemExit(f'output holds a merchant id outside this run\'s list (column {header[j]})')
                report['ids'] = report.get('ids', 0) + 1
                return keys[m.group(0)]
            cell = ID_RE.sub(to_key, cell)
            if j == oc:
                cell = labels.setdefault(cell, f'o{len(labels) + 1:03d}')
                report['order_names'] = len(labels)
            elif not NUMERIC_RE.match(cell):
                cell, n = EMAIL_RE.subn('[email]', cell)
                if n:
                    report['emails'] = report.get('emails', 0) + n
                cell, n = CLIENT_RE.subn(client, cell)
                if n:
                    report['client_accounts'] = len(clients)
                    if header[j] == 'gateway':
                        client_row = cell
                for v, p in pats:
                    if p.search(cell):
                        if generic(v):
                            report.setdefault('generic_word_hits', set()).add(v)
                        else:
                            cell = p.sub('[store]', cell)
                            report.setdefault('store_names', set()).add(v)
            r[j] = cell
        if client_row and 'formatted_gateway' in header:  # Shopify's display form of the same client account name
            r[header.index('formatted_gateway')] = client_row.replace('CLIENT', 'Client').replace('-XXXXXXX', ' Xxxxxxx')
    out = io.StringIO()
    csv.writer(out, lineterminator='\n').writerows(rows)
    return out.getvalue()


def main():
    if sys.argv[1] == '--rescrub':  # re-apply the output checks to a .csv already written (no query is sent)
        f = HERE / sys.argv[2]
        report = {}
        f.write_text(scrub(f.read_text(), ORDER_NAME_COL.get(f.with_suffix('.sql').name), report))
        print(f.name, 'rescrubbed', {k: (sorted(v) if isinstance(v, set) else v) for k, v in report.items()})
        return
    f = pathlib.Path(sys.argv[1])
    f = f if f.is_absolute() else HERE / f
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_CAP.get(f.name, 10)
    max_rows = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
    sql = f'-- base_rates_v1/{f.name}\n' + fill(f.read_text())
    res = subprocess.run([str(BQ), '/dev/stdin', str(cap), str(max_rows)], input=sql, capture_output=True, text=True)
    text = res.stdout + res.stderr
    head = text.lstrip().split('\n', 1)[0]
    if res.returncode != 0 or re.match(r'(?i)(bigquery error|error)', head):
        msg = ID_RE.sub('<id>', text.strip())[:1500]
        raise SystemExit(f'{f.name}: query failed (exit {res.returncode}):\n{msg}')
    if not text.strip():
        f.with_suffix('.csv').write_text('')
        print(f'{f.name}: no rows')
        return
    report = {}
    out = scrub(text.lstrip('\n'), ORDER_NAME_COL.get(f.name), report)
    n_rows = out.count('\n') - 1
    if n_rows >= max_rows:
        raise SystemExit(f'{f.name}: {n_rows} rows reached max_rows={max_rows}; rerun with a higher limit')
    f.with_suffix('.csv').write_text(out)
    print(f'{f.name}: {n_rows} rows -> {f.with_suffix(".csv").name}', {k: (sorted(v) if isinstance(v, set) else v) for k, v in report.items()})


if __name__ == '__main__':
    main()

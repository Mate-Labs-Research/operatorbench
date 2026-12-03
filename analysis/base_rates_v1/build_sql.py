"""Write the SQL files for the base-rate study from shared fragments, so every query uses the same window, store list,
gateway classes and keyword patterns.

Window: orders created 1-30 Oct 2026 UTC (30 days). Export reference ("as of"): 2026-12-01 00:00 UTC.
Run: venv/bin/python build_sql.py   (writes the q*.sql / v*.sql files next to this script)
Second run (base_rates_v1): the store list leaves out the held-out stores. The saved queries hold placeholders
(__STORES__ for the store list, __STORE_sNNN__ for one validation store by store key) that run_sql.py fills in when it
sends the query, so no merchant id is written into a .sql file.
"""
import pandas as pd

HERE = '<repo>/analysis/base_rates_v1'
TABLE = '`your-gcp-project.shopify.graphql_orders_all_v2`'
W0, W1 = "TIMESTAMP '2026-10-01'", "TIMESTAMP '2026-10-31'"  # created_at window, 30 days (1-30 Oct)
AS_OF = "TIMESTAMP '2026-12-01'"
STORES = '__STORES__'  # the store list (_stores_in_list.sqlfrag), filled in at run time by run_sql.py
N_LIST = len(open(f'{HERE}/_stores_in_list.sqlfrag').read().split(','))


def one(key: str) -> str:
    """Placeholder for one store, by store key (store_keys.py); run_sql.py fills in its merchant id."""
    return f'__STORE_{key}__'

g = pd.read_csv(f'{HERE}/gateway_classes.csv', keep_default_na=False)
def gw_list(classes):
    names = sorted({x.strip().lower() for x in g[g.cls.isin(classes)].gateway})
    return '(' + ','.join("'" + n.replace("'", "\\'") + "'" for n in names) + ')'
TYPED = gw_list(['manual', 'offline_generic', 'custom_other'])
MANUAL = gw_list(['manual'])
OFFLINE = gw_list(['offline_generic'])
TEST_GW = gw_list(['test'])
PROC = gw_list(['processor'])

# Free replacement / reship shorthand. RS is matched case-sensitively as a word; the rest case-insensitively.
TERMS = {
    'foc': r'(?i)\bf\.?o\.?c\b',
    'nc': r'(?i)\bn/c\b',
    'rs': r'\bRS\b',
    'nocharge': r'(?i)\b(free of charge|no charge|no-charge|at no cost)\b',
    'replac': r'(?i)\b(replac\w*|reposici\w*)',
    'reship': r'(?i)\bre-?ship\w*',
    'resend': r'(?i)\bre-?sen[dt]\w*',
    'warranty': r'(?i)\bwarrant(y|ies|ee)\b',
}
REPL_ANY = '(' + '|'.join(f'({v})' if not v.startswith('(?i)') else f'(?i:{v[4:]})' for v in TERMS.values()) + ')'
SRC_CLASS = """CASE WHEN source_name = 'web' THEN 'web' WHEN source_name = 'pos' THEN 'pos'
    WHEN source_name = 'shopify_draft_order' THEN 'draft' WHEN source_name IS NULL OR source_name = '' THEN 'none'
    WHEN STARTS_WITH(source_name, 'subscription') THEN 'subscription'
    ELSE 'app_or_channel' END"""


def per_order_txn(where_store: str) -> str:
    """Per-order features from transactions, refunds, notes and tags (orders created in the window)."""
    term_cols = ',\n    '.join(
        f"REGEXP_CONTAINS(IFNULL(note, ''), r'{v}') AS note_{k}, REGEXP_CONTAINS(tags_s, r'{v}') AS tag_{k}"
        for k, v in TERMS.items())
    return f"""base AS (
  SELECT merchant_id, id, name, created_at, processed_at, cancelled_at, test, {SRC_CLASS} AS src,
    display_financial_status AS fs, display_fulfillment_status AS ful, edited,
    IFNULL(total_price_shop_amount, 0) AS total, IFNULL(original_total_price_shop_amount, 0) AS orig_total,
    IFNULL(current_total_price_shop_amount, 0) AS cur_total, IFNULL(net_payment_shop_amount, 0) AS net_pay,
    IFNULL(total_refunded_shop_amount, 0) AS order_refunded,
    IFNULL(source_name, '') AS source_raw,
    note, ARRAY_TO_STRING(tags, ' | ') AS tags_s, transactions, refunds
  FROM {TABLE}
  WHERE {where_store}
    AND created_at >= {W0} AND created_at < {W1}
), f AS (
  SELECT b.* EXCEPT (transactions, refunds, note, tags_s),
    {term_cols},
    REGEXP_CONTAINS(IFNULL(note, ''), r'{REPL_ANY}') AS repl_note,
    REGEXP_CONTAINS(tags_s, r'{REPL_ANY}') AS repl_tag,
    REGEXP_CONTAINS(CONCAT(tags_s, ' ', IFNULL(note, ''), ' ', source_raw), r'(?i)exchang') AS exch_signal,
    -- money actually moved through processors, tenders and marketplaces (not typed, not test)
    (SELECT IFNULL(SUM(t.amount_shop_amount), 0) FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS'
        AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN {TYPED} AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN {TEST_GW}) AS collected,
    -- typed (manual / offline / custom) successful payments
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(t.amount_shop_amount), 0) AS amt, MIN(t.created_at) AS first_at,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) IN {MANUAL}) AS any_manual,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) IN {OFFLINE}) AS any_offline,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) NOT IN {MANUAL} AND LOWER(TRIM(t.gateway)) NOT IN {OFFLINE}) AS any_custom,
        LOGICAL_OR(REGEXP_CONTAINS(t.gateway, r'{REPL_ANY}') OR REGEXP_CONTAINS(t.gateway, r'(?i)reorder|devuelt')) AS repl_gw
      FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS' AND t.amount_shop_amount > 0
        AND LOWER(TRIM(t.gateway)) IN {TYPED}) AS typed,
    -- test gateway payments
    EXISTS(SELECT 1 FROM UNNEST(transactions) t WHERE t.status = 'SUCCESS' AND LOWER(TRIM(t.gateway)) IN {TEST_GW}) AS bogus_paid,
    -- successful processor approvals older than 7 days at export with no successful capture or void against them
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(a.amount_shop_amount), 0) AS amt, IFNULL(MAX(a.amount_shop_amount), 0) AS max_amt,
        MIN(a.created_at) AS first_at
      FROM UNNEST(transactions) a
      WHERE a.kind = 'AUTHORIZATION' AND a.status = 'SUCCESS' AND a.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 7 DAY)
        AND LOWER(TRIM(IFNULL(a.gateway, ''))) IN {PROC}  -- real processor approvals only (not blank / app / tender gateways)
        AND NOT EXISTS (SELECT 1 FROM UNNEST(transactions) c
                        WHERE c.parent_transaction_id = a.id AND c.status = 'SUCCESS' AND c.kind IN ('CAPTURE','VOID'))) AS lapsed,
    -- refund transactions
    (SELECT AS STRUCT COUNTIF(r.status = 'SUCCESS') AS ok_n, COUNTIF(r.status = 'FAILURE') AS fail_n,
        COUNTIF(r.status NOT IN ('SUCCESS','FAILURE')) AS other_n,
        IFNULL(SUM(IF(r.status = 'SUCCESS', r.amount_shop_amount, 0)), 0) AS ok_amt,
        IFNULL(SUM(IF(r.status = 'FAILURE', r.amount_shop_amount, 0)), 0) AS fail_amt,
        MIN(IF(r.status = 'FAILURE', r.created_at, NULL)) AS first_fail_at,
        MAX(IF(r.status = 'SUCCESS', r.created_at, NULL)) AS last_ok_at
      FROM UNNEST(transactions) r WHERE r.kind = 'REFUND') AS rf,
    -- failed refunds with no later successful refund of at least the same amount on the order
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(x.amount_shop_amount), 0) AS amt
      FROM UNNEST(transactions) x
      WHERE x.kind = 'REFUND' AND x.status = 'FAILURE'
        AND NOT EXISTS (SELECT 1 FROM UNNEST(transactions) y
                        WHERE y.kind = 'REFUND' AND y.status = 'SUCCESS' AND y.created_at > x.created_at
                          AND y.amount_shop_amount >= x.amount_shop_amount - 0.01)) AS fail_unretried,
    -- same, counting each distinct failed amount once (repeated attempts of one refund are not added up)
    (SELECT IFNULL(SUM(a), 0) FROM (
       SELECT DISTINCT x.amount_shop_amount AS a FROM UNNEST(transactions) x
       WHERE x.kind = 'REFUND' AND x.status = 'FAILURE'
         AND NOT EXISTS (SELECT 1 FROM UNNEST(transactions) y
                         WHERE y.kind = 'REFUND' AND y.status = 'SUCCESS' AND y.created_at > x.created_at
                           AND y.amount_shop_amount >= x.amount_shop_amount - 0.01))) AS fail_unretried_dedup_amt,
    -- refund records (Shopify Refund objects)
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(r.total_refunded_shop_amount), 0) AS amt,
        COUNTIF(LENGTH(TRIM(IFNULL(r.note, ''))) > 0) AS with_note,
        COUNTIF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)exchang')) AS exch_n,
        IFNULL(SUM(IF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)exchang'), r.total_refunded_shop_amount, 0)), 0) AS exch_amt,
        COUNTIF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)exchang') AND IFNULL(r.total_refunded_shop_amount, 0) = 0) AS exch_zero_n,
        COUNTIF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)\\bprice\\b|adjust|\\bmatch') AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel')) AS padj_n,
        IFNULL(SUM(IF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)\\bprice\\b|adjust|\\bmatch') AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel'), r.total_refunded_shop_amount, 0)), 0) AS padj_amt,
        COUNTIF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)price ?(adjust|match|drop|protect|diff)|sale price|price change')
                AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel|colou?r|size|switch|swap')) AS padj_strict_n,
        IFNULL(SUM(IF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)price ?(adjust|match|drop|protect|diff)|sale price|price change')
                AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel|colou?r|size|switch|swap'),
                r.total_refunded_shop_amount, 0)), 0) AS padj_strict_amt
      FROM UNNEST(refunds) r) AS rr,
    -- payment transactions (sale or approval) created after the order was processed
    (SELECT AS STRUCT
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 60) AS n_after_1m,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) BETWEEN 61 AND 1800) AS n_1m_30m,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) BETWEEN 1801 AND 86400) AS n_30m_24h,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 86400) AS n_after_24h,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 60 AND LOWER(TRIM(IFNULL(t.gateway, ''))) IN {TYPED}) AS n_after_1m_typed,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) BETWEEN 61 AND 1800 AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN {TYPED}) AS n_1m_30m_proc,
        IFNULL(SUM(IF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 60, t.amount_shop_amount, 0)), 0) AS amt_after_1m
      FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','AUTHORIZATION') AND t.status = 'SUCCESS' AND t.amount_shop_amount > 0) AS late
  FROM base b
), f2 AS (
  SELECT *, (lapsed.n > 0 AND total - collected > 0.01 AND total - collected >= 0.5 * lapsed.max_amt) AS l1 FROM f
)"""


def write(name, sql):
    open(f'{HERE}/{name}', 'w').write(sql)
    print('wrote', name)


# ---------- Query A: transaction, refund, note and tag mechanisms, one row per store ----------
A_AGG = """SELECT merchant_id,
  COUNT(*) AS orders, COUNTIF(NOT test) AS orders_nontest,
  -- denominators for money checks
  SUM(IF(NOT test AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED'), total, 0)) AS paid_total_trust,
  SUM(IF(NOT test, total, 0)) AS total_all, SUM(IF(NOT test, orig_total, 0)) AS orig_total_all,
  SUM(IF(NOT test, rr.amt, 0)) AS refund_records_amt, SUM(IF(NOT test, rr.n, 0)) AS refund_records,
  SUM(IF(NOT test, rf.ok_n + rf.fail_n + rf.other_n, 0)) AS refund_txns,
  SUM(IF(NOT test, rf.ok_amt, 0)) AS refund_txn_ok_amt,
  SUM(IF(NOT test, cur_total, 0)) AS cur_total_all,
  COUNTIF(NOT test AND rr.n > 0) AS orders_with_refund_record,
  COUNTIF(NOT test AND rf.ok_n > 0) AS orders_with_ok_refund,
  -- M1 typed payments
  COUNTIF(NOT test AND typed.n > 0) AS m1_typed_orders,
  SUM(IF(NOT test, typed.amt, 0)) AS m1_typed_amt,
  COUNTIF(NOT test AND typed.n > 0 AND src IN ('web','draft','pos','none')) AS m1_typed_staff_src,
  COUNTIF(NOT test AND typed.n > 0 AND src = 'draft') AS m1_typed_draft,
  COUNTIF(NOT test AND typed.n > 0 AND src = 'pos') AS m1_typed_pos,
  COUNTIF(NOT test AND typed.n > 0 AND src NOT IN ('web','draft','pos','none')) AS m1_typed_app_src,
  COUNTIF(NOT test AND typed.n > 0 AND typed.any_manual) AS m1_typed_manual_gw,
  COUNTIF(NOT test AND typed.n > 0 AND typed.any_offline) AS m1_typed_offline_gw,
  COUNTIF(NOT test AND typed.n > 0 AND typed.any_custom) AS m1_typed_custom_gw,
  COUNTIF(NOT test AND typed.n > 0 AND (repl_note OR repl_tag OR typed.repl_gw)) AS m1_typed_repl,
  COUNTIF(NOT test AND typed.n > 0 AND (repl_note OR repl_tag OR typed.repl_gw) AND src IN ('web','draft','pos','none')) AS m1_typed_repl_staff_src,
  COUNTIF(NOT test AND typed.n > 0 AND repl_note) AS m1_typed_repl_note,
  COUNTIF(NOT test AND typed.n > 0 AND repl_tag) AS m1_typed_repl_tag,
  COUNTIF(NOT test AND typed.n > 0 AND typed.repl_gw) AS m1_typed_repl_gw,
  SUM(IF(NOT test AND typed.n > 0 AND (repl_note OR repl_tag OR typed.repl_gw), typed.amt, 0)) AS m1_typed_repl_amt,
  SUM(IF(NOT test AND typed.n > 0 AND (repl_note OR repl_tag OR typed.repl_gw) AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED'),
         LEAST(typed.amt, total), 0)) AS m1_repl_paid_diff,
  COUNTIF(NOT test AND typed.n > 0 AND typed.amt >= total - 0.01 AND total > 0) AS m1_typed_full,
  __TERM_COUNTS__,
  -- replacement / reship shorthand on any order (typed or not)
  COUNTIF(NOT test AND (repl_note OR repl_tag)) AS repl_flag_orders,
  COUNTIF(NOT test AND (repl_note OR repl_tag) AND total = 0) AS repl_flag_zero_total,
  COUNTIF(NOT test AND (repl_note OR repl_tag) AND typed.n > 0) AS repl_flag_typed,
  -- M2 lapsed approvals
  COUNTIF(NOT test AND lapsed.n > 0) AS m2_l0,
  COUNTIF(NOT test AND l1) AS m2_l1,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NOT NULL) AS m2_l1_cancelled,
  COUNTIF(NOT test AND lapsed.n > 0 AND typed.n > 0 AND typed.first_at > lapsed.first_at) AS m2_l0_typed_after,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND typed.n > 0 AND typed.first_at > lapsed.first_at) AS m2_l1_typed_after,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND NOT (typed.n > 0 AND typed.first_at > lapsed.first_at)) AS m2_l1_open_uncollected,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND NOT (typed.n > 0 AND typed.first_at > lapsed.first_at) AND ful IN ('FULFILLED','PARTIALLY_FULFILLED')) AS m2_l1_open_shipped,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND fs = 'AUTHORIZED') AS m2_l1_shows_authorized,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND fs = 'EXPIRED') AS m2_l1_shows_expired,
  COUNTIF(NOT test AND l1 AND cancelled_at IS NULL AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED')) AS m2_l1_shows_paid,
  SUM(IF(NOT test AND l1 AND cancelled_at IS NULL AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED'),
         LEAST(total, total - collected), 0)) AS m2_paid_diff,
  SUM(IF(NOT test AND l1 AND cancelled_at IS NULL AND fs IN ('AUTHORIZED','PARTIALLY_PAID'),
         lapsed.amt, 0)) AS m2_capturable_diff,
  COUNTIF(NOT test AND fs = 'EXPIRED') AS fs_expired,
  COUNTIF(NOT test AND fs = 'AUTHORIZED' AND created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 7 DAY)) AS fs_authorized_old,
  -- M3 failed refunds
  COUNTIF(NOT test AND rf.fail_n > 0) AS m3_orders,
  SUM(IF(NOT test, rf.fail_n, 0)) AS m3_fail_txns,
  SUM(IF(NOT test, rf.fail_amt, 0)) AS m3_fail_amt,
  COUNTIF(NOT test AND rf.fail_n > 0 AND rf.last_ok_at > rf.first_fail_at) AS m3_orders_later_ok,
  SUM(IF(NOT test, fail_unretried.n, 0)) AS m3_unretried_txns,
  SUM(IF(NOT test, fail_unretried.amt, 0)) AS m3_unretried_amt,
  COUNTIF(NOT test AND fail_unretried.n > 0) AS m3_unretried_orders,
  SUM(IF(NOT test, LEAST(fail_unretried_dedup_amt, total), 0)) AS m3_unretried_amt_dedup,
  COUNTIF(NOT test AND rf.fail_n > 0 AND fs = 'PAID') AS m3_orders_still_paid,
  COUNTIF(NOT test AND rf.fail_n > 0 AND cur_total < total - 0.01) AS m3_orders_cur_total_reduced,
  SUM(IF(NOT test, rf.other_n, 0)) AS refund_txn_other_status,
  -- M4 exchange orders: exchange signal in tags / note / source name
  COUNTIF(NOT test AND exch_signal) AS m4_exch_signal_orders,
  COUNTIF(NOT test AND exch_signal AND total = 0) AS m4_exch_zero_total,
  COUNTIF(NOT test AND exch_signal AND total > 0 AND collected < 0.01) AS m4_exch_nothing_collected,
  COUNTIF(NOT test AND total = 0) AS zero_total_orders,
  -- M4 exchanges noted on refunds; M9 price adjustments noted on refunds
  SUM(IF(NOT test, rr.with_note, 0)) AS refund_records_with_note,
  SUM(IF(NOT test, rr.exch_n, 0)) AS m4_exch_refunds, SUM(IF(NOT test, rr.exch_zero_n, 0)) AS m4_exch_refunds_zero,
  SUM(IF(NOT test, rr.exch_amt, 0)) AS m4_exch_refund_amt,
  SUM(IF(NOT test, rr.padj_n, 0)) AS m9_padj_refunds, SUM(IF(NOT test, rr.padj_amt, 0)) AS m9_padj_amt,
  COUNTIF(NOT test AND rr.padj_n > 0) AS m9_padj_orders,
  SUM(IF(NOT test, rr.padj_strict_n, 0)) AS m9_strict_refunds, SUM(IF(NOT test, rr.padj_strict_amt, 0)) AS m9_strict_amt,
  -- M5 edits and payments after checkout
  COUNTIF(NOT test AND edited) AS m5_edited,
  COUNTIF(NOT test AND total > orig_total + 0.01) AS m5_grew,
  COUNTIF(NOT test AND total < orig_total - 0.01) AS m5_shrank,
  COUNTIF(NOT test AND edited AND total > orig_total + 0.01) AS m5_edited_grew,
  COUNTIF(NOT test AND late.n_after_1m > 0) AS m5_late_pay,
  COUNTIF(NOT test AND late.n_1m_30m > 0) AS m5_late_pay_1m_30m,
  COUNTIF(NOT test AND late.n_30m_24h > 0) AS m5_late_pay_30m_24h,
  COUNTIF(NOT test AND late.n_after_24h > 0) AS m5_late_pay_24h_plus,
  COUNTIF(NOT test AND late.n_after_1m_typed > 0) AS m5_late_pay_typed,
  COUNTIF(NOT test AND late.n_after_1m > 0 AND total > orig_total + 0.01) AS m5_late_pay_grew,
  COUNTIF(NOT test AND src = 'web' AND late.n_1m_30m_proc > 0) AS m5_upsell_like,
  COUNTIF(NOT test AND src = 'web' AND late.n_1m_30m_proc > 0 AND total > orig_total + 0.01) AS m5_upsell_like_grew,
  COUNTIF(NOT test AND src = 'web' AND late.n_1m_30m_proc > 0 AND edited) AS m5_upsell_like_edited,
  COUNTIF(NOT test AND late.n_after_1m > 0 AND edited) AS m5_late_pay_edited,
  SUM(IF(NOT test AND total > orig_total + 0.01, total - orig_total, 0)) AS m5_grew_diff,
  -- M11 test orders
  COUNTIF(test) AS m11_test, COUNTIF(NOT test AND bogus_paid) AS m11_bogus_not_flagged,
  SUM(IF(test AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED'), total, 0)) AS m11_test_paid_amt,
  COUNTIF(test AND fs IN ('PAID','PARTIALLY_REFUNDED','REFUNDED')) AS m11_test_paid
FROM f2
GROUP BY merchant_id
ORDER BY merchant_id"""
term_counts = ',\n  '.join(
    f"COUNTIF(NOT test AND typed.n > 0 AND (note_{k} OR tag_{k})) AS m1_term_{k}, COUNTIF(NOT test AND (note_{k} OR tag_{k})) AS any_term_{k}"
    for k in TERMS)
A_AGG = A_AGG.replace('__TERM_COUNTS__', term_counts)

write('qA_txn_mechanisms.sql',
      f'-- Mechanisms 1, 2, 3, 4 (refund notes), 5, 9, 11 per store. Orders created 1-30 Oct 2026 (30 days), {N_LIST} study stores.\n'
      '-- Aggregates only: one row per merchant_id. Nested columns read: transactions, refunds (30 days only).\n'
      f'WITH {per_order_txn(f"merchant_id IN {STORES}")}\n{A_AGG}\n')

# Single-store validation version: same aggregate for one store
VAL_STORE = 's032'  # store key; the first run's validation store, which stays in the list
write('vA_txn_mechanisms_1store.sql',
      f'-- VALIDATION: Query A aggregate for one store (store {VAL_STORE}).\n'
      f"WITH {per_order_txn(f'merchant_id = {chr(39)}{one(VAL_STORE)}{chr(39)}')}\n{A_AGG}\n")

# Single-store per-order listing of flagged orders, to read the flags against the raw transactions
LIST = """SELECT name, src, fs, ful, cancelled_at IS NOT NULL AS cancelled, total, orig_total, collected, net_pay,
  typed.n AS typed_n, typed.amt AS typed_amt, typed.repl_gw, repl_note, repl_tag,
  lapsed.n AS lapsed_n, lapsed.amt AS lapsed_amt, rf.fail_n, rf.fail_amt, fail_unretried.n AS fail_unretried_n, rr.n AS refund_records, rr.amt AS refund_records_amt, rf.ok_amt AS refund_ok_amt,
  rr.exch_n, rr.padj_n, rr.padj_strict_n, exch_signal, edited, late.n_after_1m, late.n_1m_30m_proc, late.n_1m_30m, late.n_30m_24h, late.n_after_24h
FROM f2
WHERE typed.n > 0 OR lapsed.n > 0 OR rf.fail_n > 0 OR rr.exch_n > 0 OR rr.padj_n > 0 OR late.n_after_1m > 0 OR repl_note OR repl_tag OR exch_signal
ORDER BY name
LIMIT 400"""
write('vA_txn_flags_list_1store.sql',
      f'-- VALIDATION: per-order flags for one store (store {VAL_STORE}); only order names and amounts, no customer fields.\n'
      f"WITH {per_order_txn(f'merchant_id = {chr(39)}{one(VAL_STORE)}{chr(39)}')}\n{LIST}\n")

VAL2 = 's015'
LIST2 = """SELECT name, src, fs, ful, cancelled_at IS NOT NULL AS cancelled, total, collected, net_pay, typed.n AS typed_n, typed.amt AS typed_amt,
  lapsed.n AS lapsed_n, lapsed.amt AS lapsed_amt, typed.first_at > lapsed.first_at AS typed_after
FROM f2
WHERE l1
ORDER BY name
LIMIT 300"""
write('vA_txn_flags_list_store2.sql',
      f'-- VALIDATION: lapsed-approval (L1) orders at a second store (store {VAL2}); order names and amounts only.\n'
      f"WITH {per_order_txn(f'merchant_id = {chr(39)}{one(VAL2)}{chr(39)}')}\n{LIST2}\n")


# ---------- Query B: fulfillments (mechanisms 6 and 7), one row per store ----------
NO_EVENT = "('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED')"


def per_order_ful(where_store: str) -> str:
    return f"""base AS (
  SELECT merchant_id, id, name, processed_at, test, cancelled_at, fulfillments
  FROM {TABLE}
  WHERE {where_store}
    AND created_at >= {W0} AND created_at < {W1}
), f AS (
  SELECT b.* EXCEPT (fulfillments),
    (SELECT AS STRUCT
        COUNT(*) AS n,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0) AS tracked,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)) AS tracked_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)
                AND (x.in_transit_at IS NOT NULL OR x.delivered_at IS NOT NULL)) AS scanned_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)
                AND x.in_transit_at IS NULL AND x.delivered_at IS NULL) AS unscanned_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)
                AND x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN {NO_EVENT}) AS unscanned_noevent_14d,
        MIN(x.created_at) AS first_at
      FROM UNNEST(fulfillments) x WHERE x.status = 'SUCCESS') AS fu,
    -- an unscanned label (no carrier event, >= 14 days) followed on the same order by a later fulfillment that was scanned
    EXISTS (SELECT 1 FROM UNNEST(fulfillments) x, UNNEST(fulfillments) y
            WHERE x.status = 'SUCCESS' AND y.status = 'SUCCESS' AND x.id != y.id
              AND ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)
              AND x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN {NO_EVENT}
              AND y.created_at > x.created_at AND (y.in_transit_at IS NOT NULL OR y.delivered_at IS NOT NULL)) AS unscanned_then_scanned,
    -- fulfillments whose tracking number already appeared on an earlier fulfillment of the same order
    (SELECT AS STRUCT COUNT(*) AS n,
        COUNTIF(gap_h >= 24) AS n_24h, COUNTIF(gap_h < 1) AS n_1h,
        COUNTIF(gap_h >= 24 AND delivered) AS n_24h_delivered
      FROM (
        SELECT a.id, a.delivered_at IS NOT NULL AS delivered,
          MIN(TIMESTAMP_DIFF(a.created_at, b2.created_at, HOUR)) AS gap_h
        FROM UNNEST(fulfillments) a, UNNEST(a.tracking_numbers) ta, UNNEST(fulfillments) b2, UNNEST(b2.tracking_numbers) tb
        WHERE a.status = 'SUCCESS' AND b2.status = 'SUCCESS' AND a.id != b2.id
          AND TRIM(IFNULL(ta, '')) != '' AND UPPER(TRIM(ta)) = UPPER(TRIM(tb))
          AND (b2.created_at < a.created_at OR (b2.created_at = a.created_at AND b2.id < a.id))
        GROUP BY a.id, delivered)) AS reuse
  FROM base b
)"""


B_AGG = """SELECT merchant_id,
  COUNT(*) AS orders, COUNTIF(NOT test) AS orders_nontest,
  COUNTIF(NOT test AND fu.n > 0) AS orders_fulfilled, COUNTIF(NOT test AND fu.n > 1) AS orders_multi_fulfilled,
  SUM(IF(NOT test, fu.n, 0)) AS fulfillments, SUM(IF(NOT test, fu.tracked, 0)) AS tracked,
  SUM(IF(NOT test, fu.tracked_14d, 0)) AS tracked_14d, SUM(IF(NOT test, fu.scanned_14d, 0)) AS scanned_14d,
  -- M6 unscanned labels
  SUM(IF(NOT test, fu.unscanned_14d, 0)) AS m6_unscanned_ful,
  SUM(IF(NOT test, fu.unscanned_noevent_14d, 0)) AS m6_unscanned_noevent_ful,
  COUNTIF(NOT test AND fu.unscanned_14d > 0) AS m6_unscanned_orders,
  COUNTIF(NOT test AND fu.unscanned_noevent_14d > 0) AS m6_unscanned_noevent_orders,
  COUNTIF(NOT test AND unscanned_then_scanned) AS m6_unscanned_then_scanned_orders,
  -- M7 tracking number reused from an earlier fulfillment of the same order
  SUM(IF(NOT test, reuse.n, 0)) AS m7_reused_ful, SUM(IF(NOT test, reuse.n_24h, 0)) AS m7_reused_ful_24h,
  SUM(IF(NOT test, reuse.n_1h, 0)) AS m7_reused_ful_1h, SUM(IF(NOT test, reuse.n_24h_delivered, 0)) AS m7_reused_ful_24h_delivered,
  COUNTIF(NOT test AND reuse.n > 0) AS m7_orders, COUNTIF(NOT test AND reuse.n_24h > 0) AS m7_orders_24h,
  -- calibration: hours from processing to first fulfillment (median per store), orders fulfilled
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(1)] AS ship_lag_h_p25,
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(2)] AS ship_lag_h_median,
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(3)] AS ship_lag_h_p75
FROM f
GROUP BY merchant_id
ORDER BY merchant_id"""

write('qB_fulfillment_mechanisms.sql',
      '-- Mechanisms 6 (unscanned labels) and 7 (tracking reused from an earlier fulfillment) per store.\n'
      f'-- Orders created 1-30 Oct 2026 (30 days), {N_LIST} study stores; nested fulfillments only; aggregates only.\n'
      f'WITH {per_order_ful(f"merchant_id IN {STORES}")}\n{B_AGG}\n')
write('vB_fulfillment_mechanisms_1store.sql',
      f'-- VALIDATION: Query B aggregate for one store (store {VAL_STORE}).\n'
      f"WITH {per_order_ful(f'merchant_id = {chr(39)}{one(VAL_STORE)}{chr(39)}')}\n{B_AGG}\n")
VAL3 = 's291'
write('vB_reuse_list_store3.sql',
      f'-- VALIDATION: orders with a reused tracking number or an unscanned label at one store (store {VAL3}). No tracking numbers shown.\n'
      f"WITH {per_order_ful(f'merchant_id = {chr(39)}{one(VAL3)}{chr(39)}')}\n"
      "SELECT name, fu.n, fu.tracked, fu.tracked_14d, fu.scanned_14d, fu.unscanned_14d, fu.unscanned_noevent_14d, unscanned_then_scanned,\n"
      "  reuse.n AS reused, reuse.n_24h, reuse.n_1h, reuse.n_24h_delivered\n"
      "FROM f WHERE reuse.n > 0 OR fu.unscanned_14d > 0 ORDER BY reuse.n DESC, name LIMIT 60\n")


# ---------- Query B2: unscanned labels by store x carrier (to separate "no carrier events at all" from "never scanned") ----------
CARRIER = """CASE
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'USPS|POSTAL SERVICE|STAMPS') THEN 'USPS'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'^UPS|UNITED PARCEL') THEN 'UPS'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'^FED') THEN 'FEDEX'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'DHL') THEN 'DHL'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'CANADA POST|POSTES CANADA') THEN 'CANADA POST'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'ONTRAC|LASERSHIP') THEN 'ONTRAC/LASERSHIP'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'AMAZON') THEN 'AMAZON'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'ROYAL MAIL|EVRI|PARCELFORCE|AUSTRALIA POST|SENDLE|PUROLATOR|CANPAR') THEN 'OTHER NATIONAL'
    WHEN TRIM(IFNULL(x.tracking_company, '')) = '' THEN '(blank)'
    ELSE 'OTHER' END"""

B2 = f"""-- Mechanism 6 by store x carrier: tracked SUCCESS fulfillments >= 14 days old at export (orders created 1-30 Oct 2026),
-- how many have carrier events, and how many have none (no in_transit_at / delivered_at and a no-event display status).
SELECT o.merchant_id, {CARRIER} AS carrier,
  COUNT(*) AS tracked_14d,
  COUNTIF(x.in_transit_at IS NOT NULL OR x.delivered_at IS NOT NULL) AS scanned_14d,
  COUNTIF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN {NO_EVENT}) AS unscanned_noevent_14d,
  COUNTIF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN {NO_EVENT}
          AND EXISTS (SELECT 1 FROM UNNEST(o.fulfillments) y WHERE y.status = 'SUCCESS' AND y.id != x.id AND y.created_at > x.created_at
                      AND (y.in_transit_at IS NOT NULL OR y.delivered_at IS NOT NULL))) AS unscanned_then_scanned_14d,
  COUNT(DISTINCT IF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN {NO_EVENT}, o.id, NULL)) AS unscanned_orders
FROM {TABLE} o, UNNEST(o.fulfillments) x
WHERE o.merchant_id IN __STORES__
  AND o.created_at >= {W0} AND o.created_at < {W1} AND NOT o.test
  AND x.status = 'SUCCESS' AND ARRAY_LENGTH(x.tracking_numbers) > 0
  AND x.created_at < TIMESTAMP_SUB({AS_OF}, INTERVAL 14 DAY)
GROUP BY 1, 2
ORDER BY 1, 2
"""
write('qB2_unscanned_by_carrier.sql', B2.replace('__STORES__', STORES))
write('vB2_unscanned_by_carrier_1store.sql', '-- VALIDATION (one store)\n' + B2.replace('__STORES__', f"('{one(VAL3)}')"))


# ---------- Query C: dates, sources, notes, tags, currencies, geography, order numbers (30-day window) ----------
# exact (case-sensitive) names: "PayPal" is a marketplace pass-through while "paypal" is Shopify's PayPal processor
# Marketplaces and wholesale / dropship marketplaces only (not pre-order, ad-checkout or corporate-gifting integrations).
# TikTok Shop passes the shopper's payment method through ("PayPal", "Venmo", "Apple Pay", ...): those count too.
import re as _re
MKT_RE = r'(?i)tiktok|tts pay|amazon|walmart|ebay|targetplus|shein|faire|^marketplace$|doordash|airgoods|markettime|wholster|crowdship|convictional'
PASS_THROUGH = {'PayPal', 'Venmo', 'Apple Pay', 'ApplePay', 'Google Pay', 'Klarna Pay over time', 'PayPal PayLater'}
MKT_NAMES = sorted({x.strip() for x in g[g.cls == 'marketplace'].gateway
                    if _re.search(MKT_RE, x.strip()) or x.strip() in PASS_THROUGH})
MKT_GW = '(' + ','.join("'" + n.replace("'", "\\'") + "'" for n in MKT_NAMES) + ')'
MKT_SRC_RE = r'(?i)tiktok|amazon|walmart|ebay|target|etsy|faire|shein|temu|whatnot|wayfair|nordstrom|mirakl|zalando|macy|kohl|ulta|best ?buy'
IMPORT_RE = r'(?i)import|migrat|legacy|historic|matrixify|excelify|magento|bigcommerce|woocommerce|netsuite|salesforce'


def per_order_c(where_store: str) -> str:
    return f"""base AS (
  SELECT merchant_id, id, number, created_at, processed_at, test, cancelled_at, currency_code, presentment_currency_code,
    {SRC_CLASS} AS src, IFNULL(source_name, '') AS source_raw, tags, note,
    shipping_address_country_code AS ship_cc, shipping_address_province_code AS ship_prov,
    billing_address_country_code AS bill_cc, requires_shipping,
    EXISTS (SELECT 1 FROM UNNEST(payment_gateway_names) pg WHERE TRIM(pg) IN {MKT_GW})
      OR REGEXP_CONTAINS(IFNULL(source_name, ''), r'{MKT_SRC_RE}') AS marketplace,
    REGEXP_CONTAINS(CONCAT(IFNULL(source_name, ''), ' ', ARRAY_TO_STRING(tags, ' ')), r'{IMPORT_RE}') AS import_signal,
    TIMESTAMP_DIFF(created_at, processed_at, SECOND) AS lag_s
  FROM {TABLE}
  WHERE {where_store}
    AND created_at >= {W0} AND created_at < {W1}
), home AS (
  SELECT merchant_id, APPROX_TOP_COUNT(ship_cc, 1)[OFFSET(0)].value AS home_cc
  FROM base WHERE ship_cc IS NOT NULL AND NOT test GROUP BY 1
), nums AS (
  SELECT merchant_id, number, LEAD(number) OVER (PARTITION BY merchant_id ORDER BY number) AS next_number
  FROM base WHERE NOT test AND lag_s <= 172800 AND number IS NOT NULL
), numagg AS (
  SELECT merchant_id, COUNTIF(next_number > number + 1) AS orders_followed_by_gap,
    SUM(IF(next_number > number + 1, next_number - number - 1, 0)) AS missing_numbers,
    COUNTIF(next_number = number) AS duplicate_numbers, COUNT(*) AS numbered_orders
  FROM nums GROUP BY 1
), tagagg AS (
  SELECT merchant_id, COUNT(DISTINCT LOWER(TRIM(t))) AS distinct_tags FROM base, UNNEST(tags) t WHERE NOT test GROUP BY 1
)"""


C_AGG = """SELECT b.merchant_id,
  COUNT(*) AS orders, COUNTIF(NOT test) AS orders_nontest,
  ANY_VALUE(currency_code) AS shop_currency, COUNT(DISTINCT presentment_currency_code) AS presentment_currencies,
  COUNTIF(NOT test AND presentment_currency_code != currency_code) AS orders_foreign_presentment,
  -- lag between processed_at (when the order was placed) and created_at (when the record was created)
  COUNTIF(NOT test AND lag_s < -60) AS lag_negative,
  COUNTIF(NOT test AND lag_s BETWEEN -60 AND 60) AS lag_within_1m,
  COUNTIF(NOT test AND lag_s > 60 AND lag_s <= 3600) AS lag_1m_1h,
  COUNTIF(NOT test AND lag_s > 3600 AND lag_s <= 86400) AS lag_1h_24h,
  COUNTIF(NOT test AND lag_s > 86400 AND lag_s <= 172800) AS lag_1d_2d,
  COUNTIF(NOT test AND lag_s > 172800) AS lag_over_2d,
  COUNTIF(NOT test AND DATE(created_at) != DATE(processed_at)) AS utc_date_differs,
  -- M8 imported history
  COUNTIF(NOT test AND lag_s > 172800 AND import_signal) AS m8_imported_signal,
  COUNTIF(NOT test AND import_signal) AS m8_import_signal_any_lag,
  COUNTIF(NOT test AND lag_s > 172800 AND src = 'web') AS m8_over_2d_web,
  APPROX_QUANTILES(IF(NOT test AND lag_s > 172800, lag_s / 86400.0, NULL), 10)[OFFSET(5)] AS m8_lag_days_median,
  APPROX_QUANTILES(IF(NOT test AND lag_s > 172800, lag_s / 86400.0, NULL), 10)[OFFSET(9)] AS m8_lag_days_p90,
  MAX(IF(NOT test AND lag_s > 172800, lag_s / 86400.0, NULL)) AS m8_lag_days_max,
  -- M10 late sync of marketplace orders
  COUNTIF(NOT test AND marketplace) AS mkt_orders,
  COUNTIF(NOT test AND marketplace AND lag_s > 3600) AS m10_mkt_lag_1h,
  COUNTIF(NOT test AND marketplace AND lag_s > 3600 AND lag_s <= 172800) AS m10_mkt_lag_1h_2d,
  COUNTIF(NOT test AND marketplace AND lag_s > 86400) AS m10_mkt_lag_24h,
  COUNTIF(NOT test AND marketplace AND DATE(created_at) != DATE(processed_at)) AS m10_mkt_date_differs,
  APPROX_QUANTILES(IF(NOT test AND marketplace, lag_s / 60.0, NULL), 10)[OFFSET(5)] AS m10_mkt_lag_min_median,
  APPROX_QUANTILES(IF(NOT test AND marketplace, lag_s / 60.0, NULL), 10)[OFFSET(9)] AS m10_mkt_lag_min_p90,
  COUNTIF(NOT test AND NOT marketplace AND src = 'app_or_channel' AND lag_s > 3600) AS app_nonmkt_lag_1h,
  COUNTIF(NOT test AND NOT marketplace AND src = 'app_or_channel') AS app_nonmkt_orders,
  COUNTIF(NOT test AND src = 'web' AND lag_s > 3600) AS web_lag_1h,
  -- source mix
  COUNTIF(NOT test AND src = 'web') AS src_web, COUNTIF(NOT test AND src = 'pos') AS src_pos,
  COUNTIF(NOT test AND src = 'draft') AS src_draft, COUNTIF(NOT test AND src = 'subscription') AS src_subscription,
  COUNTIF(NOT test AND src = 'app_or_channel' AND marketplace) AS src_marketplace,
  COUNTIF(NOT test AND src = 'app_or_channel' AND NOT marketplace AND REGEXP_CONTAINS(source_raw, r'^[0-9]+$')) AS src_app_id,
  COUNTIF(NOT test AND src = 'app_or_channel' AND NOT marketplace AND NOT REGEXP_CONTAINS(source_raw, r'^[0-9]+$')) AS src_other_named,
  COUNTIF(NOT test AND src = 'none') AS src_none,
  COUNT(DISTINCT IF(NOT test, source_raw, NULL)) AS distinct_sources,
  -- notes
  COUNTIF(NOT test AND LENGTH(TRIM(IFNULL(note, ''))) > 0) AS with_note,
  COUNTIF(NOT test AND LENGTH(TRIM(IFNULL(note, ''))) > 20) AS with_note_20,
  COUNTIF(NOT test AND REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\\bcx\\b|zendesk|gorgias|ticket|rma')) AS note_cs_like,
  COUNTIF(NOT test AND ARRAY_LENGTH(tags) > 0) AS with_tags,
  -- geography (home = most common shipping country of the store's orders)
  ANY_VALUE(h.home_cc) AS home_cc,
  COUNTIF(NOT test AND ship_cc IS NOT NULL) AS with_ship_country,
  COUNTIF(NOT test AND ship_cc IS NOT NULL AND ship_cc != h.home_cc) AS ship_outside_home,
  COUNTIF(NOT test AND ship_cc IS NOT NULL AND ship_cc != 'US') AS ship_outside_us,
  COUNT(DISTINCT IF(NOT test AND ship_cc = 'US', ship_prov, NULL)) AS us_states,
  COUNT(DISTINCT IF(NOT test AND ship_cc = h.home_cc, ship_prov, NULL)) AS home_provinces,
  COUNT(DISTINCT IF(NOT test, ship_cc, NULL)) AS ship_countries,
  -- order numbers
  ANY_VALUE(n.orders_followed_by_gap) AS orders_followed_by_gap, ANY_VALUE(n.missing_numbers) AS missing_numbers,
  ANY_VALUE(n.duplicate_numbers) AS duplicate_numbers, ANY_VALUE(n.numbered_orders) AS numbered_orders,
  -- tags
  ANY_VALUE(t.distinct_tags) AS distinct_tags
FROM base b
LEFT JOIN home h USING (merchant_id)
LEFT JOIN numagg n USING (merchant_id)
LEFT JOIN tagagg t USING (merchant_id)
GROUP BY b.merchant_id
ORDER BY b.merchant_id"""

write('qC_dates_sources_calibration.sql',
      '-- Mechanisms 8 (imported history) and 10 (late sync) plus calibration distributions, per store.\n'
      f'-- Orders created 1-30 Oct 2026 (30 days), {N_LIST} study stores. Scalar columns plus tags and payment_gateway_names; aggregates only.\n'
      f'WITH {per_order_c(f"merchant_id IN {STORES}")}\n{C_AGG}\n')
write('vC_dates_sources_calibration_1store.sql',
      f'-- VALIDATION: Query C for one store (store {VAL_STORE}).\n'
      f"WITH {per_order_c(f'merchant_id = {chr(39)}{one(VAL_STORE)}{chr(39)}')}\n{C_AGG}\n")

# ---------- Query C90: period totals by created_at vs processed_at (scalar columns only, 90 days) ----------
C90 = f"""-- Money check for mechanisms 8 and 10: the October total by record date (created_at) vs by order date (processed_at).
-- Scalar columns only; orders created 2 Sep - 30 Nov 2026 (90 days) so that orders placed in October but created later are seen.
-- lag = created_at - processed_at. Aggregates only, one row per store.
WITH o AS (
  SELECT merchant_id, IFNULL(total_price_shop_amount, 0) AS total, created_at, processed_at, IFNULL(source_name, '') AS source_raw,
    TIMESTAMP_DIFF(created_at, processed_at, SECOND) AS lag_s,
    created_at >= {W0} AND created_at < {W1} AS created_in,
    processed_at >= {W0} AND processed_at < {W1} AS processed_in
  FROM {TABLE}
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-09-02' AND created_at < TIMESTAMP '2026-12-01' AND NOT test
)
SELECT merchant_id,
  COUNT(*) AS orders_90d,
  COUNTIF(lag_s > 172800) AS lag_over_2d_90d,
  COUNTIF(lag_s > 30 * 86400) AS lag_over_30d_90d,
  COUNTIF(lag_s > 172800 AND REGEXP_CONTAINS(source_raw, r'(?i)matrixify|excelify|import|migrat')) AS lag_over_2d_import_tool_90d,
  COUNTIF(REGEXP_CONTAINS(source_raw, r'(?i)matrixify|excelify|import|migrat')) AS import_tool_any_lag_90d,
  COUNTIF(lag_s > 3600 AND lag_s <= 172800) AS lag_1h_2d_90d,
  SUM(IF(created_in, total, 0)) AS oct_total_by_created,
  SUM(IF(processed_in, total, 0)) AS oct_total_by_processed,
  COUNTIF(created_in) AS oct_orders_by_created, COUNTIF(processed_in) AS oct_orders_by_processed,
  -- boundary crossers by lag class
  SUM(IF(created_in AND NOT processed_in AND lag_s > 172800, total, 0)) AS in_created_not_processed_import_amt,
  SUM(IF(processed_in AND NOT created_in AND lag_s > 172800, total, 0)) AS in_processed_not_created_import_amt,
  SUM(IF(created_in AND NOT processed_in AND lag_s > 3600 AND lag_s <= 172800, total, 0)) AS in_created_not_processed_sync_amt,
  SUM(IF(processed_in AND NOT created_in AND lag_s > 3600 AND lag_s <= 172800, total, 0)) AS in_processed_not_created_sync_amt,
  SUM(IF(created_in AND NOT processed_in AND lag_s <= 3600, total, 0)) AS in_created_not_processed_other_amt,
  SUM(IF(processed_in AND NOT created_in AND lag_s <= 3600, total, 0)) AS in_processed_not_created_other_amt,
  COUNTIF(created_in AND NOT processed_in) AS n_created_not_processed, COUNTIF(processed_in AND NOT created_in) AS n_processed_not_created
FROM o
GROUP BY merchant_id
ORDER BY merchant_id
"""
write('qC90_period_totals.sql', C90.replace('__STORES__', STORES))
write('vC90_period_totals_1store.sql', '-- VALIDATION (one store)\n' + C90.replace('__STORES__', f"('{one(VAL_STORE)}')"))


# ---------- Query D: line items (catalog size per store), 30 days ----------
D = f"""-- Calibration: catalog and basket shape per store from line items. Orders created 1-30 Oct 2026, {N_LIST} study stores.
-- Nested line_items (30 days only); aggregates only.
WITH li AS (
  SELECT o.merchant_id, o.id AS order_id, x.product_id, x.variant_id, x.sku, x.quantity, x.selling_plan_id, x.product_status
  FROM {TABLE} o, UNNEST(o.line_items) x
  WHERE o.merchant_id IN __STORES__
    AND o.created_at >= {W0} AND o.created_at < {W1} AND NOT o.test
), per_order AS (
  SELECT merchant_id, order_id, COUNT(*) AS lines, SUM(quantity) AS units FROM li GROUP BY 1, 2
), lo AS (
  SELECT merchant_id, AVG(lines) AS lines_per_order, AVG(units) AS units_per_order,
    COUNTIF(lines >= 2) / COUNT(*) AS share_multi_line,
    APPROX_QUANTILES(units, 10)[OFFSET(9)] AS units_p90
  FROM per_order GROUP BY 1
)
SELECT li.merchant_id,
  COUNT(DISTINCT li.product_id) AS distinct_products, COUNT(DISTINCT li.variant_id) AS distinct_variants,
  COUNT(DISTINCT NULLIF(TRIM(li.sku), '')) AS distinct_skus, COUNT(*) AS lines,
  COUNTIF(li.product_id IS NULL) AS lines_without_product,
  COUNTIF(li.selling_plan_id IS NOT NULL) AS lines_with_selling_plan,
  COUNTIF(li.product_status IS NOT NULL AND li.product_status != 'ACTIVE') AS lines_product_not_active,
  ANY_VALUE(lo.lines_per_order) AS lines_per_order, ANY_VALUE(lo.units_per_order) AS units_per_order,
  ANY_VALUE(lo.share_multi_line) AS share_multi_line, ANY_VALUE(lo.units_p90) AS units_p90
FROM li LEFT JOIN lo USING (merchant_id)
GROUP BY li.merchant_id
ORDER BY li.merchant_id
"""
write('qD_line_items_calibration.sql', D.replace('__STORES__', STORES))
write('vD_line_items_calibration_1store.sql', '-- VALIDATION (one store)\n' + D.replace('__STORES__', f"('{one(VAL_STORE)}')"))


# ---------- Query F: gateway names per store (calibration), 30 days ----------
F = f"""-- Calibration: how many distinct payment-gateway names each store uses, by class, from successful SALE/CAPTURE
-- transactions on orders created 1-30 Oct 2026 ({N_LIST} study stores; nested transactions, 30 days). Aggregates only.
WITH t AS (
  SELECT DISTINCT o.merchant_id, TRIM(x.gateway) AS gw, LOWER(TRIM(x.gateway)) AS gw_l
  FROM {TABLE} o, UNNEST(o.transactions) x
  WHERE o.merchant_id IN __STORES__
    AND o.created_at >= {W0} AND o.created_at < {W1} AND NOT o.test
    AND x.kind IN ('SALE','CAPTURE') AND x.status = 'SUCCESS' AND x.amount_shop_amount > 0
)
SELECT merchant_id,
  COUNT(DISTINCT gw) AS gateways_all,
  COUNT(DISTINCT IF(gw_l IN {TYPED}, gw, NULL)) AS gateways_typed,
  COUNT(DISTINCT IF(gw_l IN {MANUAL}, gw, NULL)) AS gateways_manual,
  COUNT(DISTINCT IF(gw_l IN {OFFLINE}, gw, NULL)) AS gateways_offline_generic,
  COUNT(DISTINCT IF(gw_l IN {TYPED} AND gw_l NOT IN {MANUAL} AND gw_l NOT IN {OFFLINE}, gw, NULL)) AS gateways_custom_other,
  COUNT(DISTINCT IF(gw_l IN {PROC}, gw, NULL)) AS gateways_processor
FROM t
GROUP BY merchant_id
ORDER BY merchant_id
"""
write('qF_gateways_per_store.sql', F.replace('__STORES__', STORES))
write('vF_gateways_per_store_1store.sql', '-- VALIDATION (one store)\n' + F.replace('__STORES__', f"('{one(VAL_STORE)}')"))

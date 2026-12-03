-- Mechanisms 1, 2, 3, 4 (refund notes), 5, 9, 11 per store. Orders created 1-30 Oct 2026 (30 days), 538 study stores.
-- Aggregates only: one row per merchant_id. Nested columns read: transactions, refunds (30 days only).
WITH base AS (
  SELECT merchant_id, id, name, created_at, processed_at, cancelled_at, test, CASE WHEN source_name = 'web' THEN 'web' WHEN source_name = 'pos' THEN 'pos'
    WHEN source_name = 'shopify_draft_order' THEN 'draft' WHEN source_name IS NULL OR source_name = '' THEN 'none'
    WHEN STARTS_WITH(source_name, 'subscription') THEN 'subscription'
    ELSE 'app_or_channel' END AS src,
    display_financial_status AS fs, display_fulfillment_status AS ful, edited,
    IFNULL(total_price_shop_amount, 0) AS total, IFNULL(original_total_price_shop_amount, 0) AS orig_total,
    IFNULL(current_total_price_shop_amount, 0) AS cur_total, IFNULL(net_payment_shop_amount, 0) AS net_pay,
    IFNULL(total_refunded_shop_amount, 0) AS order_refunded,
    IFNULL(source_name, '') AS source_raw,
    note, ARRAY_TO_STRING(tags, ' | ') AS tags_s, transactions, refunds
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31'
), f AS (
  SELECT b.* EXCEPT (transactions, refunds, note, tags_s),
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bf\.?o\.?c\b') AS note_foc, REGEXP_CONTAINS(tags_s, r'(?i)\bf\.?o\.?c\b') AS tag_foc,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bn/c\b') AS note_nc, REGEXP_CONTAINS(tags_s, r'(?i)\bn/c\b') AS tag_nc,
    REGEXP_CONTAINS(IFNULL(note, ''), r'\bRS\b') AS note_rs, REGEXP_CONTAINS(tags_s, r'\bRS\b') AS tag_rs,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\b(free of charge|no charge|no-charge|at no cost)\b') AS note_nocharge, REGEXP_CONTAINS(tags_s, r'(?i)\b(free of charge|no charge|no-charge|at no cost)\b') AS tag_nocharge,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\b(replac\w*|reposici\w*)') AS note_replac, REGEXP_CONTAINS(tags_s, r'(?i)\b(replac\w*|reposici\w*)') AS tag_replac,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bre-?ship\w*') AS note_reship, REGEXP_CONTAINS(tags_s, r'(?i)\bre-?ship\w*') AS tag_reship,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bre-?sen[dt]\w*') AS note_resend, REGEXP_CONTAINS(tags_s, r'(?i)\bre-?sen[dt]\w*') AS tag_resend,
    REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bwarrant(y|ies|ee)\b') AS note_warranty, REGEXP_CONTAINS(tags_s, r'(?i)\bwarrant(y|ies|ee)\b') AS tag_warranty,
    REGEXP_CONTAINS(IFNULL(note, ''), r'((?i:\bf\.?o\.?c\b)|(?i:\bn/c\b)|(\bRS\b)|(?i:\b(free of charge|no charge|no-charge|at no cost)\b)|(?i:\b(replac\w*|reposici\w*))|(?i:\bre-?ship\w*)|(?i:\bre-?sen[dt]\w*)|(?i:\bwarrant(y|ies|ee)\b))') AS repl_note,
    REGEXP_CONTAINS(tags_s, r'((?i:\bf\.?o\.?c\b)|(?i:\bn/c\b)|(\bRS\b)|(?i:\b(free of charge|no charge|no-charge|at no cost)\b)|(?i:\b(replac\w*|reposici\w*))|(?i:\bre-?ship\w*)|(?i:\bre-?sen[dt]\w*)|(?i:\bwarrant(y|ies|ee)\b))') AS repl_tag,
    REGEXP_CONTAINS(CONCAT(tags_s, ' ', IFNULL(note, ''), ' ', source_raw), r'(?i)exchang') AS exch_signal,
    -- money actually moved through processors, tenders and marketplaces (not typed, not test)
    (SELECT IFNULL(SUM(t.amount_shop_amount), 0) FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS'
        AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','package protection reorders','pay by wire','square','zelle') AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN ('bogus')) AS collected,
    -- typed (manual / offline / custom) successful payments
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(t.amount_shop_amount), 0) AS amt, MIN(t.created_at) AS first_at,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) IN ('manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)')) AS any_manual,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','no charge','pay by wire','square','zelle')) AS any_offline,
        LOGICAL_OR(LOWER(TRIM(t.gateway)) NOT IN ('manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)') AND LOWER(TRIM(t.gateway)) NOT IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','no charge','pay by wire','square','zelle')) AS any_custom,
        LOGICAL_OR(REGEXP_CONTAINS(t.gateway, r'((?i:\bf\.?o\.?c\b)|(?i:\bn/c\b)|(\bRS\b)|(?i:\b(free of charge|no charge|no-charge|at no cost)\b)|(?i:\b(replac\w*|reposici\w*))|(?i:\bre-?ship\w*)|(?i:\bre-?sen[dt]\w*)|(?i:\bwarrant(y|ies|ee)\b))') OR REGEXP_CONTAINS(t.gateway, r'(?i)reorder|devuelt')) AS repl_gw
      FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS' AND t.amount_shop_amount > 0
        AND LOWER(TRIM(t.gateway)) IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','package protection reorders','pay by wire','square','zelle')) AS typed,
    -- test gateway payments
    EXISTS(SELECT 1 FROM UNNEST(transactions) t WHERE t.status = 'SUCCESS' AND LOWER(TRIM(t.gateway)) IN ('bogus')) AS bogus_paid,
    -- successful processor approvals older than 7 days at export with no successful capture or void against them
    (SELECT AS STRUCT COUNT(*) AS n, IFNULL(SUM(a.amount_shop_amount), 0) AS amt, IFNULL(MAX(a.amount_shop_amount), 0) AS max_amt,
        MIN(a.created_at) AS first_at
      FROM UNNEST(transactions) a
      WHERE a.kind = 'AUTHORIZATION' AND a.status = 'SUCCESS' AND a.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 7 DAY)
        AND LOWER(TRIM(IFNULL(a.gateway, ''))) IN ('$ afterpay','adyen payments - credit cards','affirm','affirm payments app','afterpay','afterpay (new)','afterpay - useepay','afterpay us (new)','airwallex - cards and local payment methods','airwallex global payments (auto-capture)','airwallex klarna','alipay','alphapay','antom (ant intl) - alipay+','applepay','authorize','authorize.net','bitpay','bizum','braintree','bread pay','cash app pay','clearpay','croissant pay','cybersource','flex pay | buy now, pay later','flow_commerce','fps','global-e onsite payments','global-e payments','googlepay','klarna','klarna - oceanpayment','klarna - useepay','klarna test for [store]','local payment methods','oceanpayment','pay with flex','pay with fsa/hsa','payoneer checkout','payoneer checkout affirm','payoneer checkout afterpay','payoneer checkout klarna','payoneer checkout native cards','paypal','paypal braintree','paypal braintree + paypal express checkout','paypal commerce','paypal express checkout','paypal express checkout + paypal braintree','progressive leasing','resolve pay','revolut pay','sensepass - afterpay','sensepass - klarna','sezzle payments','shopify_payments','shopifypayments','snap checkout','solana pay','stripe','stripe - full','stripe card payments','stripe direct charge','stripev2','synchrony financing – pay over time','truemed','zip (us)','zip payments (us)')  -- real processor approvals only (not blank / app / tender gateways)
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
        COUNTIF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)\bprice\b|adjust|\bmatch') AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel')) AS padj_n,
        IFNULL(SUM(IF(REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)\bprice\b|adjust|\bmatch') AND NOT REGEXP_CONTAINS(IFNULL(r.note, ''), r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel'), r.total_refunded_shop_amount, 0)), 0) AS padj_amt,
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
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 60 AND LOWER(TRIM(IFNULL(t.gateway, ''))) IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','package protection reorders','pay by wire','square','zelle')) AS n_after_1m_typed,
        COUNTIF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) BETWEEN 61 AND 1800 AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','package protection reorders','pay by wire','square','zelle')) AS n_1m_30m_proc,
        IFNULL(SUM(IF(TIMESTAMP_DIFF(t.created_at, b.processed_at, SECOND) > 60, t.amount_shop_amount, 0)), 0) AS amt_after_1m
      FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','AUTHORIZATION') AND t.status = 'SUCCESS' AND t.amount_shop_amount > 0) AS late
  FROM base b
), f2 AS (
  SELECT *, (lapsed.n > 0 AND total - collected > 0.01 AND total - collected >= 0.5 * lapsed.max_amt) AS l1 FROM f
)
SELECT merchant_id,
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
  COUNTIF(NOT test AND typed.n > 0 AND (note_foc OR tag_foc)) AS m1_term_foc, COUNTIF(NOT test AND (note_foc OR tag_foc)) AS any_term_foc,
  COUNTIF(NOT test AND typed.n > 0 AND (note_nc OR tag_nc)) AS m1_term_nc, COUNTIF(NOT test AND (note_nc OR tag_nc)) AS any_term_nc,
  COUNTIF(NOT test AND typed.n > 0 AND (note_rs OR tag_rs)) AS m1_term_rs, COUNTIF(NOT test AND (note_rs OR tag_rs)) AS any_term_rs,
  COUNTIF(NOT test AND typed.n > 0 AND (note_nocharge OR tag_nocharge)) AS m1_term_nocharge, COUNTIF(NOT test AND (note_nocharge OR tag_nocharge)) AS any_term_nocharge,
  COUNTIF(NOT test AND typed.n > 0 AND (note_replac OR tag_replac)) AS m1_term_replac, COUNTIF(NOT test AND (note_replac OR tag_replac)) AS any_term_replac,
  COUNTIF(NOT test AND typed.n > 0 AND (note_reship OR tag_reship)) AS m1_term_reship, COUNTIF(NOT test AND (note_reship OR tag_reship)) AS any_term_reship,
  COUNTIF(NOT test AND typed.n > 0 AND (note_resend OR tag_resend)) AS m1_term_resend, COUNTIF(NOT test AND (note_resend OR tag_resend)) AS any_term_resend,
  COUNTIF(NOT test AND typed.n > 0 AND (note_warranty OR tag_warranty)) AS m1_term_warranty, COUNTIF(NOT test AND (note_warranty OR tag_warranty)) AS any_term_warranty,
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
ORDER BY merchant_id

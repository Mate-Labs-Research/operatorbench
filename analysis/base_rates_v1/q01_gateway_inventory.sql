-- Gateway inventory across the 538 study stores, orders created 1-30 Oct 2026 (30 days; nested transactions only).
-- One row per (gateway, formatted_gateway). Emails, @handles and long digit runs in names are masked.
-- Counts are of transactions, by kind/status, plus the number of stores using the name and the source mix of the orders.
WITH t AS (
  SELECT o.merchant_id, o.id AS order_id,
    CASE WHEN o.source_name = 'web' THEN 'web' WHEN o.source_name = 'pos' THEN 'pos'
         WHEN o.source_name = 'shopify_draft_order' THEN 'draft' WHEN o.source_name IS NULL THEN 'null'
         WHEN REGEXP_CONTAINS(o.source_name, r'^[0-9]+$') THEN 'app_id' ELSE 'other' END AS src,
    x.kind, x.status, x.amount_shop_amount AS amt,
    REGEXP_REPLACE(REGEXP_REPLACE(REGEXP_REPLACE(x.gateway, r'\S+@\S+', '[email]'), r'@\w+', '[handle]'), r'[0-9]{6,}', '[digits]') AS gateway,
    REGEXP_REPLACE(REGEXP_REPLACE(REGEXP_REPLACE(x.formatted_gateway, r'\S+@\S+', '[email]'), r'@\w+', '[handle]'), r'[0-9]{6,}', '[digits]') AS fgateway
  FROM `your-gcp-project.shopify.graphql_orders_all_v2` o, UNNEST(o.transactions) x
  WHERE o.merchant_id IN __STORES__
    AND o.created_at >= TIMESTAMP '2026-10-01' AND o.created_at < TIMESTAMP '2026-10-31'
)
SELECT gateway, fgateway AS formatted_gateway,
  COUNT(DISTINCT merchant_id) AS stores,
  COUNTIF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS') AS paid_txns,
  COUNT(DISTINCT IF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS', order_id, NULL)) AS paid_orders,
  ROUND(SUM(IF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS', amt, 0)), 0) AS paid_amount,
  COUNTIF(kind = 'AUTHORIZATION' AND status = 'SUCCESS') AS auth_ok,
  COUNTIF(kind = 'REFUND' AND status = 'SUCCESS') AS refund_ok,
  COUNTIF(kind = 'REFUND' AND status = 'FAILURE') AS refund_fail,
  COUNTIF(status NOT IN ('SUCCESS','FAILURE')) AS other_status,
  COUNTIF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS' AND src = 'web') AS paid_web,
  COUNTIF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS' AND src = 'draft') AS paid_draft,
  COUNTIF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS' AND src = 'pos') AS paid_pos,
  COUNTIF(kind IN ('SALE','CAPTURE') AND status = 'SUCCESS' AND src IN ('app_id','other','null')) AS paid_app_other
FROM t
GROUP BY 1, 2
ORDER BY stores DESC, paid_txns DESC

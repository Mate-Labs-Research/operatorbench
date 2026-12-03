-- Money check for mechanisms 8 and 10: the October total by record date (created_at) vs by order date (processed_at).
-- Scalar columns only; orders created 2 Sep - 30 Nov 2026 (90 days) so that orders placed in October but created later are seen.
-- lag = created_at - processed_at. Aggregates only, one row per store.
WITH o AS (
  SELECT merchant_id, IFNULL(total_price_shop_amount, 0) AS total, created_at, processed_at, IFNULL(source_name, '') AS source_raw,
    TIMESTAMP_DIFF(created_at, processed_at, SECOND) AS lag_s,
    created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AS created_in,
    processed_at >= TIMESTAMP '2026-10-01' AND processed_at < TIMESTAMP '2026-10-31' AS processed_in
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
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

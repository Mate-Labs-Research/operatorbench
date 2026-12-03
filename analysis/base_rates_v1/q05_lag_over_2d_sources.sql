-- Orders created 1-30 Oct 2026 whose order date (processed_at) is more than 2 days before the record was created:
-- which sources they come from (source name, number of stores, median lag in days). Aggregates only.
SELECT IFNULL(source_name, '(null)') AS source_name, COUNT(*) AS orders, COUNT(DISTINCT merchant_id) AS stores,
  APPROX_QUANTILES(TIMESTAMP_DIFF(created_at, processed_at, HOUR) / 24.0, 4)[OFFSET(2)] AS median_lag_days,
  COUNTIF(IFNULL(total_price_shop_amount, 0) = 0) AS zero_total
FROM `your-gcp-project.shopify.graphql_orders_all_v2`
WHERE merchant_id IN __STORES__
  AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND NOT test
  AND TIMESTAMP_DIFF(created_at, processed_at, SECOND) > 172800
GROUP BY 1 ORDER BY orders DESC LIMIT 40

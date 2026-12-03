-- What $0 orders look like: top source names and top tags (lower case) of non-test orders with total_price = 0,
-- orders created 1-30 Oct 2026. Tags shown only if used at >= 3 stores (all-store run) so store-specific tags stay out.
WITH o AS (
  SELECT merchant_id, id, IFNULL(source_name, '(null)') AS source_name, tags,
    IFNULL(total_price_shop_amount, 0) = 0 AS zero_total
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND NOT test
)
SELECT 'source' AS kind, source_name AS value, COUNT(*) AS zero_orders, COUNT(DISTINCT merchant_id) AS stores
FROM o WHERE zero_total GROUP BY 1, 2 HAVING zero_orders >= 20
UNION ALL
SELECT 'tag', LOWER(TRIM(t)), COUNT(DISTINCT id), COUNT(DISTINCT merchant_id)
FROM o, UNNEST(tags) t WHERE zero_total GROUP BY 1, 2 HAVING COUNT(DISTINCT merchant_id) >= 3 AND COUNT(DISTINCT id) >= 20
ORDER BY kind, zero_orders DESC
LIMIT 300

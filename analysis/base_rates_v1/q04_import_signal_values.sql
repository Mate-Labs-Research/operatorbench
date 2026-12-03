-- Which source names and tags match the import keyword pattern, and how often those orders are dated (processed_at)
-- more than 2 days before their record was created. Orders created 1-30 Oct 2026; values used at >= 2 stores or >= 50 orders.
WITH o AS (
  SELECT merchant_id, id, IFNULL(source_name, '') AS source_name, tags, TIMESTAMP_DIFF(created_at, processed_at, SECOND) > 172800 AS lag2d
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND NOT test
)
SELECT 'source' AS kind, source_name AS value, COUNT(*) AS orders, COUNTIF(lag2d) AS lag_over_2d, COUNT(DISTINCT merchant_id) AS stores
FROM o WHERE REGEXP_CONTAINS(source_name, r'(?i)import|migrat|legacy|historic|matrixify|excelify|magento|bigcommerce|woocommerce|netsuite|salesforce')
GROUP BY 1, 2
UNION ALL
SELECT 'tag', LOWER(TRIM(t)), COUNT(DISTINCT id), COUNT(DISTINCT IF(lag2d, id, NULL)), COUNT(DISTINCT merchant_id)
FROM o, UNNEST(tags) t WHERE REGEXP_CONTAINS(t, r'(?i)import|migrat|legacy|historic|matrixify|excelify|magento|bigcommerce|woocommerce|netsuite|salesforce')
GROUP BY 1, 2
HAVING COUNT(DISTINCT merchant_id) >= 2 OR COUNT(DISTINCT id) >= 50
ORDER BY orders DESC LIMIT 60

-- Calibration: catalog and basket shape per store from line items. Orders created 1-30 Oct 2026, 538 study stores.
-- Nested line_items (30 days only); aggregates only.
WITH li AS (
  SELECT o.merchant_id, o.id AS order_id, x.product_id, x.variant_id, x.sku, x.quantity, x.selling_plan_id, x.product_status
  FROM `your-gcp-project.shopify.graphql_orders_all_v2` o, UNNEST(o.line_items) x
  WHERE o.merchant_id IN __STORES__
    AND o.created_at >= TIMESTAMP '2026-10-01' AND o.created_at < TIMESTAMP '2026-10-31' AND NOT o.test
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

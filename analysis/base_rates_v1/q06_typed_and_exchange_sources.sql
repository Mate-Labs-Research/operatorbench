-- Where typed payments and credit-paid exchange orders come from: top source names (app ids are not personal data)
-- among non-test orders created 1-30 Oct 2026 at the 538 study stores. Nested transactions, 30 days; aggregates only.
WITH o AS (
  SELECT merchant_id, IFNULL(source_name, '(null)') AS source_name,
    REGEXP_CONTAINS(CONCAT(ARRAY_TO_STRING(tags, ' '), ' ', IFNULL(note, ''), ' ', IFNULL(source_name, '')), r'(?i)exchang') AS exch,
    IFNULL(total_price_shop_amount, 0) AS total,
    EXISTS (SELECT 1 FROM UNNEST(transactions) t WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS' AND t.amount_shop_amount > 0
            AND LOWER(TRIM(t.gateway)) IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','nordstrom only','orden devuelta','package protection reorders','pay by invoice','pay by wire','reposicion','square','ups deposit','zelle')) AS typed,
    (SELECT IFNULL(SUM(t.amount_shop_amount), 0) FROM UNNEST(transactions) t
      WHERE t.kind IN ('SALE','CAPTURE') AND t.status = 'SUCCESS'
        AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN ('ach payment','bank deposit','bank transfer/split payment','cash','cash in store','credit terms','employee payroll deduction','external credit','external payment','external terminal - american express','external terminal - debit','external terminal - mastercard','external terminal - visa','manual','manual (assumed)','manual (nordstrom)','manual (paypal braintree)','manual (paypal)','no charge','nordstrom only','orden devuelta','package protection reorders','pay by invoice','pay by wire','reposicion','square','ups deposit','zelle') AND LOWER(TRIM(IFNULL(t.gateway, ''))) NOT IN ('bogus')) AS collected
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31' AND NOT test
)
SELECT source_name, COUNTIF(typed) AS typed_orders, COUNT(DISTINCT IF(typed, merchant_id, NULL)) AS typed_stores,
  COUNTIF(exch AND total > 0 AND collected < 0.01) AS exch_nothing_collected, COUNTIF(exch AND total > 0 AND collected < 0.01 AND typed) AS exch_nothing_collected_typed,
  COUNT(DISTINCT IF(exch AND total > 0 AND collected < 0.01, merchant_id, NULL)) AS exch_nc_stores
FROM o
GROUP BY 1
HAVING typed_orders >= 200 OR exch_nothing_collected >= 200
ORDER BY typed_orders DESC

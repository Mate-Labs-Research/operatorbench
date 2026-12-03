-- Refund-note templates across the 538 study stores, orders created 1-30 Oct 2026 (nested refunds, 30 days).
-- Template = note lower-cased, digits -> #, first 70 chars. Only templates used >= 20 times or at >= 2 stores (and >= 5 times),
-- and only those hitting the price-adjustment or exchange keyword families, so the regexes can be checked.
WITH r AS (
  SELECT o.merchant_id, SUBSTR(LOWER(REGEXP_REPLACE(x.note, r'[0-9]+', '#')), 1, 70) AS note_template, x.note,
    x.total_refunded_shop_amount AS amt
  FROM `your-gcp-project.shopify.graphql_orders_all_v2` o, UNNEST(o.refunds) x
  WHERE o.merchant_id IN __STORES__
    AND o.created_at >= TIMESTAMP '2026-10-01' AND o.created_at < TIMESTAMP '2026-10-31'
    AND LENGTH(TRIM(IFNULL(x.note, ''))) > 0
)
SELECT note_template,
  REGEXP_CONTAINS(note_template, r'(?i)\bprice\b|adjust|\bmatch') AS padj_broad,
  REGEXP_CONTAINS(note_template, r'(?i)price ?(adjust|match|drop|protect|diff)|sale price|price change') AS padj_strict,
  REGEXP_CONTAINS(note_template, r'(?i)restock|return|exchang|damage|defect|wrong item|missing|lost|never (arrived|received)|cancel') AS return_kw,
  REGEXP_CONTAINS(note_template, r'(?i)exchang') AS exch_kw,
  COUNT(*) AS refunds, COUNT(DISTINCT merchant_id) AS stores, COUNTIF(amt = 0) AS zero_amt
FROM r
WHERE REGEXP_CONTAINS(note_template, r'(?i)\bprice\b|adjust|\bmatch|exchang')
GROUP BY 1, 2, 3, 4, 5
HAVING refunds >= 20 OR (stores >= 2 AND refunds >= 5)
ORDER BY refunds DESC
LIMIT 150

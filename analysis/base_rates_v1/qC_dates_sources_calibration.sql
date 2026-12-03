-- Mechanisms 8 (imported history) and 10 (late sync) plus calibration distributions, per store.
-- Orders created 1-30 Oct 2026 (30 days), 538 study stores. Scalar columns plus tags and payment_gateway_names; aggregates only.
WITH base AS (
  SELECT merchant_id, id, number, created_at, processed_at, test, cancelled_at, currency_code, presentment_currency_code,
    CASE WHEN source_name = 'web' THEN 'web' WHEN source_name = 'pos' THEN 'pos'
    WHEN source_name = 'shopify_draft_order' THEN 'draft' WHEN source_name IS NULL OR source_name = '' THEN 'none'
    WHEN STARTS_WITH(source_name, 'subscription') THEN 'subscription'
    ELSE 'app_or_channel' END AS src, IFNULL(source_name, '') AS source_raw, tags, note,
    shipping_address_country_code AS ship_cc, shipping_address_province_code AS ship_prov,
    billing_address_country_code AS bill_cc, requires_shipping,
    EXISTS (SELECT 1 FROM UNNEST(payment_gateway_names) pg WHERE TRIM(pg) IN ('Amazon.com','Apple Pay','ApplePay + TikTok Shop Balance','Convictional','Credit/debit card + TikTok Shop Balance','EBAY','Faire','Google Pay','Google Pay + TikTok Shop Balance','Klarna Pay over time','Klarna Pay over time + TikTok Shop Balance','MARKETPLACE','MarketTime','PayPal','PayPal + TikTok Shop Balance','PayPal PayLater','PayPal PayLater + TikTok Shop Balance','SHEIN','TTS Pay','TikTok PayLater','TikTok PayLater + TikTok Shop Balance','TikTok PayLater Powered by Klarna','TikTok PayLater Powered by Klarna + TikTok Shop Balance','TikTok Shop Balance','TikTok Shop Balance + PayPal','TikTok payments','Tiktok','Venmo','Venmo + TikTok Shop Balance','Walmart','Walmart Canada','Wholster - Net 30','Wholster - Net 5','Wholster - Standard Payment','airgoods','amazon','ebay','targetplus','tiktok','tiktok_shop','walmart'))
      OR REGEXP_CONTAINS(IFNULL(source_name, ''), r'(?i)tiktok|amazon|walmart|ebay|target|etsy|faire|shein|temu|whatnot|wayfair|nordstrom|mirakl|zalando|macy|kohl|ulta|best ?buy') AS marketplace,
    REGEXP_CONTAINS(CONCAT(IFNULL(source_name, ''), ' ', ARRAY_TO_STRING(tags, ' ')), r'(?i)import|migrat|legacy|historic|matrixify|excelify|magento|bigcommerce|woocommerce|netsuite|salesforce') AS import_signal,
    TIMESTAMP_DIFF(created_at, processed_at, SECOND) AS lag_s
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31'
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
)
SELECT b.merchant_id,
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
  COUNTIF(NOT test AND REGEXP_CONTAINS(IFNULL(note, ''), r'(?i)\bcx\b|zendesk|gorgias|ticket|rma')) AS note_cs_like,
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
ORDER BY b.merchant_id

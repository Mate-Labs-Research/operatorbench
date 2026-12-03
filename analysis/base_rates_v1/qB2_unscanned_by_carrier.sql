-- Mechanism 6 by store x carrier: tracked SUCCESS fulfillments >= 14 days old at export (orders created 1-30 Oct 2026),
-- how many have carrier events, and how many have none (no in_transit_at / delivered_at and a no-event display status).
SELECT o.merchant_id, CASE
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'USPS|POSTAL SERVICE|STAMPS') THEN 'USPS'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'^UPS|UNITED PARCEL') THEN 'UPS'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'^FED') THEN 'FEDEX'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'DHL') THEN 'DHL'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'CANADA POST|POSTES CANADA') THEN 'CANADA POST'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'ONTRAC|LASERSHIP') THEN 'ONTRAC/LASERSHIP'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'AMAZON') THEN 'AMAZON'
    WHEN REGEXP_CONTAINS(UPPER(IFNULL(x.tracking_company, '')), r'ROYAL MAIL|EVRI|PARCELFORCE|AUSTRALIA POST|SENDLE|PUROLATOR|CANPAR') THEN 'OTHER NATIONAL'
    WHEN TRIM(IFNULL(x.tracking_company, '')) = '' THEN '(blank)'
    ELSE 'OTHER' END AS carrier,
  COUNT(*) AS tracked_14d,
  COUNTIF(x.in_transit_at IS NOT NULL OR x.delivered_at IS NOT NULL) AS scanned_14d,
  COUNTIF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN ('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED')) AS unscanned_noevent_14d,
  COUNTIF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN ('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED')
          AND EXISTS (SELECT 1 FROM UNNEST(o.fulfillments) y WHERE y.status = 'SUCCESS' AND y.id != x.id AND y.created_at > x.created_at
                      AND (y.in_transit_at IS NOT NULL OR y.delivered_at IS NOT NULL))) AS unscanned_then_scanned_14d,
  COUNT(DISTINCT IF(x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN ('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED'), o.id, NULL)) AS unscanned_orders
FROM `your-gcp-project.shopify.graphql_orders_all_v2` o, UNNEST(o.fulfillments) x
WHERE o.merchant_id IN __STORES__
  AND o.created_at >= TIMESTAMP '2026-10-01' AND o.created_at < TIMESTAMP '2026-10-31' AND NOT o.test
  AND x.status = 'SUCCESS' AND ARRAY_LENGTH(x.tracking_numbers) > 0
  AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)
GROUP BY 1, 2
ORDER BY 1, 2

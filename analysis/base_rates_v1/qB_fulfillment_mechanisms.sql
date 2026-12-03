-- Mechanisms 6 (unscanned labels) and 7 (tracking reused from an earlier fulfillment) per store.
-- Orders created 1-30 Oct 2026 (30 days), 538 study stores; nested fulfillments only; aggregates only.
WITH base AS (
  SELECT merchant_id, id, name, processed_at, test, cancelled_at, fulfillments
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id IN __STORES__
    AND created_at >= TIMESTAMP '2026-10-01' AND created_at < TIMESTAMP '2026-10-31'
), f AS (
  SELECT b.* EXCEPT (fulfillments),
    (SELECT AS STRUCT
        COUNT(*) AS n,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0) AS tracked,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)) AS tracked_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)
                AND (x.in_transit_at IS NOT NULL OR x.delivered_at IS NOT NULL)) AS scanned_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)
                AND x.in_transit_at IS NULL AND x.delivered_at IS NULL) AS unscanned_14d,
        COUNTIF(ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)
                AND x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN ('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED')) AS unscanned_noevent_14d,
        MIN(x.created_at) AS first_at
      FROM UNNEST(fulfillments) x WHERE x.status = 'SUCCESS') AS fu,
    -- an unscanned label (no carrier event, >= 14 days) followed on the same order by a later fulfillment that was scanned
    EXISTS (SELECT 1 FROM UNNEST(fulfillments) x, UNNEST(fulfillments) y
            WHERE x.status = 'SUCCESS' AND y.status = 'SUCCESS' AND x.id != y.id
              AND ARRAY_LENGTH(x.tracking_numbers) > 0 AND x.created_at < TIMESTAMP_SUB(TIMESTAMP '2026-12-01', INTERVAL 14 DAY)
              AND x.in_transit_at IS NULL AND x.delivered_at IS NULL AND x.display_status IN ('CONFIRMED','LABEL_PRINTED','LABEL_PURCHASED','FULFILLED','SUBMITTED','MARKED_AS_FULFILLED')
              AND y.created_at > x.created_at AND (y.in_transit_at IS NOT NULL OR y.delivered_at IS NOT NULL)) AS unscanned_then_scanned,
    -- fulfillments whose tracking number already appeared on an earlier fulfillment of the same order
    (SELECT AS STRUCT COUNT(*) AS n,
        COUNTIF(gap_h >= 24) AS n_24h, COUNTIF(gap_h < 1) AS n_1h,
        COUNTIF(gap_h >= 24 AND delivered) AS n_24h_delivered
      FROM (
        SELECT a.id, a.delivered_at IS NOT NULL AS delivered,
          MIN(TIMESTAMP_DIFF(a.created_at, b2.created_at, HOUR)) AS gap_h
        FROM UNNEST(fulfillments) a, UNNEST(a.tracking_numbers) ta, UNNEST(fulfillments) b2, UNNEST(b2.tracking_numbers) tb
        WHERE a.status = 'SUCCESS' AND b2.status = 'SUCCESS' AND a.id != b2.id
          AND TRIM(IFNULL(ta, '')) != '' AND UPPER(TRIM(ta)) = UPPER(TRIM(tb))
          AND (b2.created_at < a.created_at OR (b2.created_at = a.created_at AND b2.id < a.id))
        GROUP BY a.id, delivered)) AS reuse
  FROM base b
)
SELECT merchant_id,
  COUNT(*) AS orders, COUNTIF(NOT test) AS orders_nontest,
  COUNTIF(NOT test AND fu.n > 0) AS orders_fulfilled, COUNTIF(NOT test AND fu.n > 1) AS orders_multi_fulfilled,
  SUM(IF(NOT test, fu.n, 0)) AS fulfillments, SUM(IF(NOT test, fu.tracked, 0)) AS tracked,
  SUM(IF(NOT test, fu.tracked_14d, 0)) AS tracked_14d, SUM(IF(NOT test, fu.scanned_14d, 0)) AS scanned_14d,
  -- M6 unscanned labels
  SUM(IF(NOT test, fu.unscanned_14d, 0)) AS m6_unscanned_ful,
  SUM(IF(NOT test, fu.unscanned_noevent_14d, 0)) AS m6_unscanned_noevent_ful,
  COUNTIF(NOT test AND fu.unscanned_14d > 0) AS m6_unscanned_orders,
  COUNTIF(NOT test AND fu.unscanned_noevent_14d > 0) AS m6_unscanned_noevent_orders,
  COUNTIF(NOT test AND unscanned_then_scanned) AS m6_unscanned_then_scanned_orders,
  -- M7 tracking number reused from an earlier fulfillment of the same order
  SUM(IF(NOT test, reuse.n, 0)) AS m7_reused_ful, SUM(IF(NOT test, reuse.n_24h, 0)) AS m7_reused_ful_24h,
  SUM(IF(NOT test, reuse.n_1h, 0)) AS m7_reused_ful_1h, SUM(IF(NOT test, reuse.n_24h_delivered, 0)) AS m7_reused_ful_24h_delivered,
  COUNTIF(NOT test AND reuse.n > 0) AS m7_orders, COUNTIF(NOT test AND reuse.n_24h > 0) AS m7_orders_24h,
  -- calibration: hours from processing to first fulfillment (median per store), orders fulfilled
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(1)] AS ship_lag_h_p25,
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(2)] AS ship_lag_h_median,
  APPROX_QUANTILES(IF(NOT test AND fu.n > 0, TIMESTAMP_DIFF(fu.first_at, processed_at, MINUTE) / 60.0, NULL), 4)[OFFSET(3)] AS ship_lag_h_p75
FROM f
GROUP BY merchant_id
ORDER BY merchant_id

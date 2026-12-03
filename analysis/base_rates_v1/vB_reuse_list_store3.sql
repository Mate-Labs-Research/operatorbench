-- VALIDATION: orders with a reused tracking number or an unscanned label at one store (store s291). No tracking numbers shown.
WITH base AS (
  SELECT merchant_id, id, name, processed_at, test, cancelled_at, fulfillments
  FROM `your-gcp-project.shopify.graphql_orders_all_v2`
  WHERE merchant_id = '__STORE_s291__'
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
SELECT name, fu.n, fu.tracked, fu.tracked_14d, fu.scanned_14d, fu.unscanned_14d, fu.unscanned_noevent_14d, unscanned_then_scanned,
  reuse.n AS reused, reuse.n_24h, reuse.n_1h, reuse.n_24h_delivered
FROM f WHERE reuse.n > 0 OR fu.unscanned_14d > 0 ORDER BY reuse.n DESC, name LIMIT 60
